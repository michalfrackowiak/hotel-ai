from datetime import date, timedelta
from unittest.mock import Mock, patch

from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from bookings.models import Booking, BookingConfirmation, Price, Room

from . import scenario_simulator
from .conversation import new_conversation
from .models import Conversation, ParserSample, Scenario, ScenarioStep, ScenarioTransition, ScenarioVersion, StaffHandover
from .scenario_dispatch import RETRY_COUNT, advance_pinned_turn
from .scenario_publication import publish_scenario_version, review_scenario_selection, rollback_scenario_version
from .scenario_validation import APPROVED_STEPS, APPROVED_TRANSITIONS


class ScenarioSimulatorTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff = get_user_model().objects.create_superuser(username="simulator-reviewer")

    def setUp(self):
        self.client.force_login(self.staff)

    def make_version(
        self, language, channel, configurations=None, extra_edges=(), *, scenario=None, number=1, base_version=None,
    ):
        scenario = scenario or Scenario.objects.create(language=language, channel=channel)
        version = ScenarioVersion.objects.create(scenario=scenario, number=number, base_version=base_version)
        configurations = configurations or {}
        steps = {
            key: ScenarioStep.objects.create(version=version, key=key, configuration=configurations.get(key, {}))
            for key in sorted(APPROVED_STEPS)
            if key != "welcome" or language == "pl"
        }
        edges = [
            (source, event, target)
            for source, outcomes in APPROVED_TRANSITIONS.items()
            if source in steps
            for event, target in outcomes.items()
        ]
        ScenarioTransition.objects.bulk_create(
            ScenarioTransition(source=steps[source], event=event, target=steps[target])
            for source, event, target in (*edges, *extra_edges)
        )
        return version

    def preview(self, version, stage, **values):
        response = self.client.post(
            reverse("admin:reception_scenarioversion_flow", args=[version.pk]),
            {"stage": stage, **values},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["flow_errors"], [])
        self.assertEqual(response.context["simulation_form"].errors, {})
        return response.context["simulation"]

    @override_settings(HOTEL_PIPER_URL="http://127.0.0.1:1234")
    @patch("django.utils.timezone.localdate", return_value=date(2030, 1, 1))
    def test_published_browser_scopes_keep_pinned_prompts_through_replacement_and_rollback(self, _today):
        def select(version, action="publish"):
            review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action=action)
            operation = publish_scenario_version if action == "publish" else rollback_scenario_version
            operation(
                version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
                expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
            )

        def turn(guest, language, **payload):
            response = guest.post(
                reverse("reception-message"), {"language": language, **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        scopes = {}
        for language, channel in (("en", "chat"), ("en", "voice"), ("pl", "chat"), ("pl", "voice")):
            scenario = Scenario.objects.create(language=language, channel=channel)
            versions = []
            for number in (1, 2):
                text = f"{language} {channel} {number}: " + (
                    "When will you leave?" if language == "en" else "Kiedy kończy się pobyt?"
                )
                configuration = (
                    {"voice_parts": [{"text": text, "seconds": 0, "listen": False}]}
                    if channel == "voice" else {"chat_text": text}
                )
                version = self.make_version(
                    language, channel, {"check_out": configuration}, scenario=scenario, number=number,
                )
                versions.append((version, text))
            select(versions[0][0])
            scopes[(language, channel)] = versions

        for (language, channel), ((original, original_text), (replacement, replacement_text)) in scopes.items():
            with self.subTest(language=language, channel=channel):
                voice = channel == "voice"
                entry_payload = {"voice": True} if voice else {}
                reply_payload = {"voice": True, "transcript": True} if voice else {}
                reply = "tomorrow" if language == "en" else "jutro"
                stage = "check_in" if language == "en" else "welcome"
                input_mode = "transcribed" if voice else "typed"

                original_guest = Client()
                original_entry = turn(original_guest, language, reset=True, **entry_payload)
                select(replacement)
                replacement_guest = Client()
                replacement_entry = turn(replacement_guest, language, reset=True, **entry_payload)
                original_result = turn(
                    original_guest, language, revision=original_entry["revision"], message=reply, **reply_payload,
                )
                select(original, action="rollback")
                replacement_result = turn(
                    replacement_guest, language, revision=replacement_entry["revision"], message=reply, **reply_payload,
                )
                rollback_guest = Client()
                rollback_entry = turn(rollback_guest, language, reset=True, **entry_payload)
                rollback_result = turn(
                    rollback_guest, language, revision=rollback_entry["revision"], message=reply, **reply_payload,
                )

                for version, text, results in (
                    (original, original_text, (original_result, rollback_result)),
                    (replacement, replacement_text, (replacement_result,)),
                ):
                    preview = self.preview(version, stage, reply=reply, reply_input_mode=input_mode)
                    self.assertEqual(preview["stage"], "check_out")
                    self.assertEqual(preview["voice"][0]["text"] if voice else preview["chat"], text)
                    for result in results:
                        self.assertEqual(result["stage"], preview["stage"])
                        self.assertEqual(result["booking_summary"]["check_in"], preview["arrival"])
                        self.assertEqual(result["voice_parts"][0]["text"] if voice else result["reply"], text)
                        saved = Conversation.objects.get(state__revision=result["revision"])
                        self.assertEqual(saved.state["scenario_pin"]["version_id"], version.pk)

    def test_polish_welcome_language_switch_uses_builtin_english_arrival(self):
        version = self.make_version("pl", "voice")

        preview = self.preview(version, "welcome", reply="English")

        self.assertEqual((preview["language"], preview["stage"]), ("en", "check_in"))
        self.assertIn("please state your planned arrival date", preview["chat"])
        self.assertTrue(preview["voice"])
        self.assertEqual({part["language"] for part in preview["voice"]}, {"en"})
        self.assertEqual(preview["decisions"], [])

    def test_receipt_preview_covers_waiting_and_unverified_delivery_outcomes(self):
        for language, method, waiting, unverified, reference, channel in (
            ("en", "email", "Waiting for confirmation.", "We could not verify {channel}.", "Code {reference}.", "email"),
            ("pl", "sms", "Czekamy na potwierdzenie.", "Nie potwierdziliśmy wysyłki {channel}.", "Kod {reference}.", "SMS-em"),
        ):
            with self.subTest(language=language, method=method):
                version = self.make_version(language, "chat", {
                    "delivery_pending": {"receipt_waiting_chat_text": waiting},
                    "completed": {
                        "receipt_unconfirmed_chat_text": unverified,
                        "receipt_reference_chat_text": reference,
                    },
                })
                with patch("reception.receipt.BookingConfirmation.objects.filter", side_effect=AssertionError):
                    waiting_outcomes = ("pending_waiting", "retry_waiting") if method == "sms" else ("pending_waiting",)
                    for receipt_outcome in waiting_outcomes:
                        before = self.preview(version, f"receipt_{method}", receipt_outcome=receipt_outcome)
                        self.assertEqual((before["stage"], before["chat"]), ("delivery_pending", waiting))
                        self.assertEqual(before["decisions"], [("delivery_pending", "retry", "delivery_pending")])
                    unverified_outcomes = ("failed", "uncertain", "missing")
                    if method == "sms":
                        unverified_outcomes += ("retry_unverified",)
                    for receipt_outcome in unverified_outcomes:
                        result = self.preview(version, f"receipt_{method}", receipt_outcome=receipt_outcome)
                        self.assertEqual(result["stage"], "completed")
                        self.assertEqual(result["decisions"], [("delivery_pending", "dispatch_unverified", "completed")])
                        self.assertIn(unverified.format(channel=channel), result["chat"])
                        self.assertIn(reference.format(reference="DEMO-REFERENCE"), result["chat"])
        self.assertFalse(BookingConfirmation.objects.exists())

    def test_receipt_preview_rejects_sms_retry_statuses_for_email(self):
        version = self.make_version("en", "chat")
        url = reverse("admin:reception_scenarioversion_flow", args=[version.pk])
        for outcome in ("retry_waiting", "retry_unverified"):
            response = self.client.post(url, {"stage": "receipt_email", "receipt_outcome": outcome})
            self.assertEqual(response.status_code, 200)
            self.assertIsNone(response.context["simulation"])
            self.assertIn("SMS receipts only", response.context["simulation_form"].errors["receipt_outcome"][0])

    def test_requested_handover_uses_distinct_pinned_chat_wording_on_the_voice_page(self):
        message = "Napisz do recepcji tutaj."
        version = self.make_version("pl", "voice", {"handover": {
            "voice_parts": [{"text": "Recepcja pomoże.", "seconds": 0, "listen": False}],
        }})
        default = self.preview(version, "requested_handover")
        self.assertEqual(default["chat"], "Możesz tutaj zostawić wiadomość dla pracownika recepcji.")
        self.assertEqual(default["voice"], [])
        step = version.steps.get(key="handover")
        editor = self.client.get(reverse("admin:reception_scenariostep_change", args=[step.pk]))
        self.assertContains(editor, "requested_handover_chat_text")
        self.assertNotContains(editor, "requested_handover_voice_parts")
        step.configuration["requested_handover_chat_text"] = message
        step.save(update_fields=["configuration"])
        preview = self.preview(version, "requested_handover")
        self.assertEqual((preview["stage"], preview["chat"], preview["decisions"]), ("handover", message, []))
        self.assertFalse(StaffHandover.objects.exists())
        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        self.assertIn(message, "\n".join(review.diff))
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        guest = Client()

        def post(**payload):
            return guest.post(
                reverse("reception-message"), {"language": "pl", **payload}, content_type="application/json",
            )

        opening = post(reset=True, voice=True).json()
        payload = {"revision": opening["revision"], "handover": True, "voice": True}
        result = post(**payload)
        self.assertEqual(result.status_code, 200)
        self.assertEqual((result.json()["stage"], result.json()["reply"]), ("handover", message))
        self.assertNotIn("voice_parts", result.json())
        self.assertTrue(post(**payload).json()["stale"])
        self.assertEqual(post(start=True, resume=True).json()["reply"], message)
        self.assertFalse(StaffHandover.objects.get().messages.exists())

    def test_final_voice_silence_can_keep_chat_open_without_changing_chat_timeout(self):
        version = self.make_version("pl", "voice", {"welcome": {"voice_timeout": "continue_in_chat"}})

        voice = self.preview(version, "welcome_voice_timeout")
        chat = self.preview(version, "welcome_timeout")

        self.assertTrue(voice["continue_in_chat"])
        self.assertEqual(voice["stage"], "welcome")
        self.assertTrue(voice["chat"])
        self.assertEqual((voice["voice"], voice["voice_fallback"], voice["decisions"]), ([], "", []))
        self.assertFalse(chat["continue_in_chat"])
        self.assertEqual(chat["stage"], "check_in")
        self.assertEqual(chat["decisions"], [("welcome", "timeout", "check_in")])

    @override_settings(HOTEL_PIPER_URL="http://127.0.0.1:1234")
    def test_arrival_timeout_uses_inherited_wording_only_for_approved_handover(self):
        for language, channel, field, timeout_text, fallback_text in (
            ("en", "chat", "chat_text", "An arrival reply timed out.", "Reception will help."),
            ("pl", "voice", "voice_parts", "Czas odpowiedzi minął.", "Recepcja pomoże."),
        ):
            with self.subTest(language=language, channel=channel):
                timeout_wording = timeout_text
                fallback_wording = fallback_text
                if channel == "voice":
                    timeout_wording = [{"text": timeout_text, "seconds": 0, "listen": False}]
                    fallback_wording = [{"text": fallback_text, "seconds": 0, "listen": False}]
                shared = self.make_version(language, "shared", {
                    "check_in": {f"arrival_timeout_handover_{field}": timeout_wording},
                    "handover": {field: fallback_wording},
                })
                ScenarioVersion.objects.filter(pk=shared.pk).update(published_at=timezone.now())
                version = self.make_version(language, channel, base_version=shared)
                voice = channel == "voice"
                fixture = "arrival_voice_timeout" if voice else "arrival_chat_timeout"
                preview = self.preview(version, fixture)
                self.assertEqual(preview["decisions"], [("check_in", "timeout", "handover")])
                self.assertEqual(preview["voice"][0]["text"] if voice else preview["chat"], timeout_text)
                ordinary = self.preview(version, "check_in", reply="????")
                self.assertEqual(ordinary["voice"][0]["text"] if voice else ordinary["chat"], fallback_text)

                review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
                self.assertIn(timeout_text, "\n".join(review.diff))
                publish_scenario_version(
                    version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
                    expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
                )
                guest = Client()

                def post(**payload):
                    response = guest.post(
                        reverse("reception-message"), {"language": language, **payload}, content_type="application/json",
                    )
                    self.assertEqual(response.status_code, 200, response.content)
                    return response.json()

                voice_payload = {"voice": True} if voice else {}
                entry = post(reset=True, **voice_payload)
                if language == "pl":
                    entry = post(revision=entry["revision"], timeout=True, **voice_payload)
                self.assertEqual(entry["stage"], "check_in")
                handovers = StaffHandover.objects.count()
                result = post(revision=entry["revision"], timeout=True, **voice_payload)
                self.assertEqual(result["stage"], "handover")
                resume = post(start=True, resume=True, **voice_payload)
                for outcome in (result, resume):
                    self.assertEqual(outcome["voice_parts"][0]["text"] if voice else outcome["reply"], timeout_text)
                if voice:
                    with patch("reception.views.synthesize", return_value=b"test audio") as synthesize:
                        audio = guest.post(reverse("reception-audio"), {
                            "revision": result["revision"], "part": 0, "voice_key": result["voice_key"],
                        }, content_type="application/json")
                    self.assertEqual(audio.status_code, 200)
                    synthesize.assert_called_once_with(timeout_text, language)
                self.assertEqual(StaffHandover.objects.count(), handovers + 1)
                self.assertFalse(StaffHandover.objects.latest("pk").messages.exists())

    def test_arrival_timeout_keeps_primary_wording_without_an_override_and_respects_continue_in_chat(self):
        version = self.make_version("en", "chat", {"handover": {"chat_text": "Reception will help."}})
        fallback = self.preview(version, "arrival_chat_timeout")
        self.assertEqual((fallback["stage"], fallback["chat"]), ("handover", "Reception will help."))
        step = version.steps.get(key="check_in")
        step.configuration = {
            "voice_timeout": "continue_in_chat",
            "arrival_timeout_handover_chat_text": "An arrival reply timed out.",
        }
        step.save(update_fields=["configuration"])
        continued = self.preview(version, "arrival_voice_timeout")
        self.assertEqual((continued["stage"], continued["decisions"]), ("check_in", []))
        self.assertTrue(continued["continue_in_chat"])
        self.assertNotIn("An arrival reply timed out.", continued["chat"])

    def test_missing_arrival_timeout_edge_keeps_the_current_prompt(self):
        resolve = Mock(return_value=None)
        result = advance_pinned_turn(
            new_conversation("en", "check_in"), "", None, timeout=True, resolve_transition=resolve,
        )
        self.assertEqual((result["stage"], result["prompt_key"]), ("check_in", "check_in"))
        self.assertEqual(resolve.call_args.args[1], "timeout")

    def test_unrecognized_arrival_uses_its_own_prompt_in_preview_and_browser(self):
        timeout_text = "The arrival request timed out."
        unrecognized_text = "Reception can help with your arrival date."
        version = self.make_version("en", "chat", {"check_in": {
            "arrival_timeout_handover_chat_text": timeout_text,
            "arrival_unrecognized_handover_chat_text": unrecognized_text,
        }})
        reply = "an unclear date"
        result = self.preview(version, "check_in", reply=reply)
        self.assertEqual(result["decisions"], [("check_in", "unrecognized", "handover")])
        self.assertEqual(result["chat"], unrecognized_text)
        self.assertEqual(self.preview(version, "arrival_chat_timeout")["chat"], timeout_text)
        self.assertEqual(self.preview(version, "check_in", reply="tomorrow")["stage"], "check_out")

        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        self.assertIn(unrecognized_text, "\n".join(review.diff))
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        guest = Client()

        def post(**payload):
            return guest.post(
                reverse("reception-message"), {"language": "en", **payload}, content_type="application/json",
            )

        start = post(reset=True).json()
        turn = {"revision": start["revision"], "message": reply}
        response = post(**turn)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["reply"], unrecognized_text)
        self.assertEqual(post(**turn).json()["stale"], True)
        self.assertEqual(post(start=True, resume=True).json()["reply"], unrecognized_text)
        handover = StaffHandover.objects.get()
        self.assertEqual(list(handover.messages.values_list("text", flat=True)), [reply])

    def test_legacy_arrival_handover_wording_falls_back_for_voice_preview(self):
        primary = {"text": "Recepcja pomoże.", "seconds": 0, "listen": False}
        edited = {**primary, "text": "Recepcja pomoże ustalić termin."}
        version = self.make_version("pl", "voice", {"handover": {"voice_parts": [primary]}})
        reply = "nieczytelna odpowiedź"
        before = self.preview(version, "check_in", reply=reply)
        self.assertEqual(before["voice"], [{**primary, "language": "pl"}])
        step = version.steps.get(key="check_in")
        step.configuration = {"arrival_unrecognized_handover_voice_parts": [edited]}
        step.save(update_fields=["configuration"])
        unrecognized = self.preview(version, "check_in", reply=reply)
        self.assertEqual(unrecognized["voice"], [{**edited, "language": "pl"}])
        self.assertEqual(unrecognized["chat"], before["chat"])
        self.assertEqual(self.preview(version, "arrival_voice_timeout")["voice"], before["voice"])

    def test_later_voice_silence_keeps_fictional_booking_at_its_current_step(self):
        stages = {
            "check_out": "check_out", "guests": "guests", "room": "room", "confirm": "confirm",
            "delivery": "delivery", "email": "email", "phone": "phone",
            "confirm_email": "contact_confirm", "confirm_sms": "contact_confirm",
        }
        for language, channel in (("en", "chat"), ("pl", "voice")):
            version = self.make_version(
                language, channel, {
                    "contact_confirm": {"voice_silence_seconds": 7, "voice_timeout": "continue_in_chat"},
                    "check_out": {"voice_timeout": "default"},
                },
            )
            for fixture, stage in stages.items():
                with self.subTest(language=language, channel=channel, stage=fixture):
                    preview = self.preview(version, f"{fixture}_voice_timeout")
                    self.assertEqual((preview["language"], preview["stage"]), (language, stage))
                    self.assertEqual(preview["voice_silence_seconds"], 7 if stage == "contact_confirm" else None)
                    self.assertTrue(preview["voice_stopped"])
                    self.assertEqual(preview["continue_in_chat"], stage == "contact_confirm")
                    self.assertTrue(preview["chat"])
                    self.assertEqual((preview["voice"], preview["voice_fallback"], preview["decisions"]), ([], "", []))
                    if fixture == "confirm_email":
                        self.assertIn("guest@example.com", preview["chat"])
                    if fixture == "confirm_sms":
                        self.assertIn("5550142", preview["chat"].replace(" ", ""))
        self.assertFalse(Booking.objects.exists())
        self.assertFalse(BookingConfirmation.objects.exists())
        self.assertFalse(StaffHandover.objects.exists())

    def test_later_voice_timeout_payload_and_no_op_for_voice_and_chat_pins(self):
        for language, channel, yes in (("en", "chat", "yes"), ("pl", "voice", "tak")):
            with self.subTest(language=language, channel=channel):
                shared = self.make_version(language, "shared", {"delivery": {
                    "voice_timeout": "continue_in_chat", "retry_limit": 2,
                }}, (("delivery", "retry_exhausted", "handover"),))
                ScenarioVersion.objects.filter(pk=shared.pk).update(published_at=timezone.now())
                version = self.make_version(language, channel, base_version=shared)
                self.assertTrue(self.preview(version, "delivery_voice_timeout")["continue_in_chat"])
                review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
                self.assertIn("Voice timeout action: End voice and continue in chat", "\n".join(review.diff))
                publish_scenario_version(
                    version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
                    expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
                )
                room, _ = Room.objects.get_or_create(code="DEMO-ROOM", defaults={"capacity": 2})
                Price.objects.get_or_create(room=room, defaults={"nightly_rate": 120})
                guest = Client()

                def post(expected_status=200, **payload):
                    response = guest.post(
                        reverse("reception-message"), {"language": language, **payload}, content_type="application/json",
                    )
                    self.assertEqual(response.status_code, expected_status, response.content)
                    return response.json()

                result = post(reset=True, **({"voice": True} if channel == "voice" else {}))
                result = post(revision=result["revision"], dates={"check_in": "2030-01-05", "check_out": "2030-01-08"})
                for answer in ("2", "1"):
                    result = post(revision=result["revision"], message=answer, voice=True, transcript=True)
                self.assertEqual(result["stage"], "confirm")
                self.assertNotIn("voice_timeout_continue_in_chat", result)
                result = post(revision=result["revision"], message=yes, voice=True, transcript=True)
                result = post(revision=result["revision"], message="postcard", voice=True, transcript=True)
                self.assertEqual(result["stage"], "delivery")
                self.assertIs(result["voice_timeout_continue_in_chat"], True)
                saved = Conversation.objects.get(state__revision=result["revision"])
                self.assertEqual(saved.state[RETRY_COUNT], 1)
                self.assertEqual(saved.state["scenario_pin"]["version_id"], version.pk)

                stale = post(409, revision=result["revision"], timeout=True, voice=True)
                self.assertEqual((stale["stage"], stale["revision"]), ("delivery", result["revision"]))
                self.assertEqual(Conversation.objects.get(pk=saved.pk).state, saved.state)
                resumed = post(revision=result["revision"], message="email")
                self.assertEqual(resumed["stage"], "email")
                self.assertFalse(Booking.objects.exists())
                self.assertFalse(BookingConfirmation.objects.exists())
                self.assertFalse(StaffHandover.objects.exists())

    def test_bilingual_arrival_preview_extracts_a_stay_from_noisy_input(self):
        today = date(2030, 1, 15)
        for language, reply in (
            ("en", "strike of will be the from tomorrow for three days"),
            ("pl", "trzask będzie od jutra na trzy dni"),
        ):
            with self.subTest(language=language):
                version = self.make_version(language, "chat", {"check_in": {"arrival_input": "require_range"}})
                with patch("reception.parsing.timezone.localdate", return_value=today):
                    preview = self.preview(version, "check_in", reply=reply)

                self.assertEqual(preview["arrival"], (today + timedelta(days=1)).isoformat())
                self.assertEqual(preview["departure"], (today + timedelta(days=4)).isoformat())
                self.assertEqual(preview["stage"], "guests")
                self.assertEqual(preview["decisions"], [("check_in", "stay_dates", "guests")])

    @patch("django.utils.timezone.localdate", return_value=date(2030, 1, 1))
    def test_inherited_numeric_date_order_applies_to_simulator_and_only_new_browser_drafts(self, _today):
        shared = self.make_version("pl", "shared", {"check_in": {"numeric_date_order": "mdy"}})
        ScenarioVersion.objects.filter(pk=shared.pk).update(published_at=timezone.now())
        original = self.make_version("pl", "chat")

        def publish(version):
            review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
            publish_scenario_version(
                version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
                expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
            )
            return review

        def turn(client, **payload):
            response = client.post(
                reverse("reception-message"), {"language": "pl", **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        publish(original)
        old_client = Client()
        old_welcome = turn(old_client, reset=True)
        edited = self.make_version("pl", "chat", scenario=original.scenario, number=2, base_version=shared)
        checkout_step = edited.steps.get(key="check_out")
        editor_url = reverse("admin:reception_scenariostep_change", args=[checkout_step.pk])
        self.assertContains(self.client.get(editor_url), "Numeric date order")
        invalid = self.client.post(editor_url, {"position": 0, "numeric_date_order": "ymd"})
        self.assertIn("numeric_date_order", invalid.context["adminform"].form.errors)
        self.assertEqual(self.client.post(editor_url, {"position": 0, "numeric_date_order": "dmy"}).status_code, 302)
        stay = self.preview(edited, "welcome", reply="01/05/2030 do 01/08/2030")
        self.assertEqual((stay["arrival"], stay["departure"]), ("2030-01-05", "2030-01-08"))
        checkout = self.preview(edited, "check_out", reply="07/01/2030")
        self.assertEqual(checkout["departure"], "2030-01-07")
        corrected = self.preview(edited, "check_in", reply="słabe nagranie", fictional_correction="03/06/2030")
        self.assertTrue(corrected["correction_applied"])
        self.assertEqual(corrected["arrival"], "2030-06-03")

        review = publish(edited)
        self.assertIn("Numeric date order: Month / day / year", "\n".join(review.diff))
        self.assertIn("Numeric date order: Day / month / year", "\n".join(review.diff))
        self.assertEqual(edited.steps.get(key="check_in").configuration, {"numeric_date_order": "mdy"})

        old_arrival = turn(old_client, revision=old_welcome["revision"], message="01/05/2030")
        self.assertEqual(old_arrival["stage"], "check_out")
        self.assertEqual(old_arrival["booking_summary"]["check_in"], "2030-05-01")
        new_client = Client()
        new_welcome = turn(new_client, reset=True)
        arrival = turn(new_client, revision=new_welcome["revision"], message="01/05/2030")
        self.assertEqual(arrival["stage"], "check_out")
        self.assertEqual(arrival["booking_summary"]["check_in"], stay["arrival"])
        departure = turn(new_client, revision=arrival["revision"], message="07/01/2030")
        self.assertEqual(departure["stage"], "guests")
        self.assertEqual(departure["booking_summary"]["check_out"], checkout["departure"])
        new_welcome = turn(new_client, reset=True)
        live_stay = turn(new_client, revision=new_welcome["revision"], message="01/05/2030 do 01/08/2030")
        self.assertEqual(live_stay["stage"], "guests")
        self.assertEqual(live_stay["booking_summary"]["check_in"], stay["arrival"])
        self.assertEqual(live_stay["booking_summary"]["check_out"], stay["departure"])

    def test_guest_preview_applies_fictional_correction_and_model_only_when_allowed(self):
        version = self.make_version("en", "chat")
        corrected = self.preview(version, "guests", reply="garbled party", fictional_correction="2")
        fallback = self.preview(version, "guests", reply="garbled party", fictional_model_value="2")
        parsed = self.preview(version, "guests", reply="three guests", fictional_model_value="2")

        self.assertTrue(corrected["correction_applied"])
        self.assertIn("Used", fallback["model_outcome"])
        for preview in (corrected, fallback):
            self.assertEqual((preview["stage"], preview["guests"]), ("room", 2))
            self.assertIn("Demo Double", preview["chat"])
            self.assertIn("Demo Family", preview["chat"])
        self.assertEqual((parsed["stage"], parsed["guests"]), ("room", 3))
        self.assertIn("built-in parser found", parsed["model_outcome"])

        guest_step = version.steps.get(key="guests")
        guest_step.configuration = {"parser_corrections": "skip", "parser_fallback": "built_in_only"}
        guest_step.save(update_fields=["configuration"])
        skipped = self.preview(
            version, "guests", reply="garbled party", fictional_correction="2", fictional_model_value="2",
        )
        self.assertFalse(skipped["correction_applied"])
        self.assertIn("built-in parser only", skipped["model_outcome"])
        self.assertEqual((skipped["stage"], skipped["guests"]), ("guests", None))
        self.assertEqual(skipped["decisions"], [("guests", "retry", "guests")])
        self.assertFalse(ParserSample.objects.exists())

    def test_chat_scenario_previews_transcribed_input_with_pinned_chat_prompt(self):
        version = self.make_version("en", "chat", {"room": {"chat_text": "Choose a fictional room: {options}."}})
        preview = self.preview(
            version, "guests", reply="three guests", reply_input_mode="transcribed", fictional_correction="2",
        )

        self.assertEqual(preview["reply_input_mode"], "Unedited microphone transcript")
        self.assertEqual((preview["stage"], preview["guests"]), ("room", 2))
        self.assertTrue(preview["correction_applied"])
        self.assertIn("Choose a fictional room:", preview["chat"])
        self.assertFalse(ParserSample.objects.exists())

    def test_voice_scenario_typed_input_uses_chat_protection_and_selected_voice_behavior(self):
        version = self.make_version("en", "voice")
        url = reverse("admin:reception_scenarioversion_flow", args=[version.pk])
        for mode, voice in (("typed", False), ("typed_voice", True)):
            with self.subTest(mode=mode):
                request = {"stage": "guests", "reply": "three guests", "reply_input_mode": mode}
                response = self.client.post(url, {**request, "fictional_correction": "2"})
                self.assertEqual(response.status_code, 200)
                self.assertIsNone(response.context["simulation"])
                errors = response.context["simulation_form"].errors
                self.assertIn("direct booking value", errors["fictional_correction"][0])
                with patch.object(
                    scenario_simulator, "advance_counted_turn", wraps=scenario_simulator.advance_counted_turn,
                ) as advance:
                    preview = self.preview(version, "guests", reply="three guests", reply_input_mode=mode)
                    self.assertIs(advance.call_args.kwargs["voice"], voice)
                self.assertEqual((preview["stage"], preview["guests"]), ("room", 3))

        default = self.preview(version, "guests", reply="three guests", fictional_correction="2")
        self.assertEqual(default["reply_input_mode"], "Unedited microphone transcript")
        self.assertTrue(default["correction_applied"])

    def test_fictional_room_correction_respects_options_and_pinned_policy(self):
        version = self.make_version("en", "chat")
        with patch("reception.parser_training.Room.objects.filter", side_effect=AssertionError("Looked up real rooms")):
            corrected = self.preview(version, "room", reply="rum fumble", fictional_correction="Demo Family")
            unavailable = self.preview(version, "room", reply="rum fumble", fictional_correction="option 3")
            step = version.steps.get(key="room")
            step.configuration = {"parser_corrections": "skip"}
            step.save(update_fields=["configuration"])
            skipped = self.preview(version, "room", reply="rum fumble", fictional_correction="2")

        self.assertTrue(corrected["correction_applied"])
        self.assertEqual((corrected["stage"], corrected["selected_room"]), ("confirm", "Demo Family"))
        self.assertFalse(unavailable["correction_applied"])
        self.assertEqual(unavailable["stage"], "room")
        self.assertFalse(skipped["corrections_allowed"])
        self.assertEqual(skipped["stage"], "room")

    def test_fictional_contact_corrections_enter_review_without_saving(self):
        for language, stage, reply, correction in (
            ("en", "email", "guest monkey example dot com", "guest@example.com"),
            ("pl", "phone", "znak plusa 1 202 555 0142", "+12025550142"),
        ):
            with self.subTest(stage=stage):
                version = self.make_version(language, "voice")
                preview = self.preview(version, stage, reply=reply, fictional_correction=correction)
                self.assertTrue(preview["correction_applied"])
                self.assertEqual((preview["stage"], preview["contact_candidate"]), ("contact_confirm", correction))
                step = version.steps.get(key=stage)
                step.configuration = {"parser_corrections": "skip"}
                step.save(update_fields=["configuration"])
                skipped = self.preview(version, stage, reply=reply, fictional_correction=correction)
                self.assertFalse(skipped["corrections_allowed"])
                self.assertEqual((skipped["stage"], skipped["contact_candidate"]), (stage, None))
        self.assertFalse(ParserSample.objects.exists())
        self.assertFalse(Booking.objects.exists())
        self.assertFalse(BookingConfirmation.objects.exists())

    def test_simulator_rejects_unsafe_fictional_corrections(self):
        version = self.make_version("en", "chat")
        for stage, reply, correction in (
            ("room", "Demo Double", "Demo Family"),
            ("room", "rum fumble", "other room"),
            ("email", "guest monkey example dot com", "other@example.com"),
            ("email", "guest monkey private dot example dot com", "guest@private.example.com"),
            ("phone", "plus sign 1 202 555 0142", "+12025550143"),
            ("phone", "plus sign 1 202 555 0200", "+12025550200"),
        ):
            with self.subTest(stage=stage, correction=correction):
                response = self.client.post(
                    reverse("admin:reception_scenarioversion_flow", args=[version.pk]),
                    {"stage": stage, "reply": reply, "fictional_correction": correction},
                )
                self.assertEqual(response.status_code, 200)
                self.assertIn("fictional_correction", response.context["simulation_form"].errors)
                self.assertIsNone(response.context["simulation"])

    def test_retry_limit_previews_handover_without_creating_records(self):
        voice = {"text": "Reception can help with your guest count.", "seconds": 0, "listen": False}
        version = self.make_version(
            "en", "voice", {
                "guests": {"retry_limit": 2, "retry_limit_handover_voice_parts": [voice]},
                "room": {"retry_limit": 1},
                "handover": {"voice_parts": [{**voice, "text": "Reception will help."}]},
            }, (("guests", "retry_exhausted", "handover"), ("room", "retry_exhausted", "handover")),
        )

        retry = self.preview(version, "guests", reply="garbled party")
        exhausted = self.preview(version, "guests", reply="garbled party", prior_retries="1")

        self.assertEqual((retry["stage"], retry["resulting_retry_count"]), ("guests", 1))
        self.assertFalse(retry["retry_handover"])
        self.assertEqual(exhausted["stage"], "handover")
        self.assertTrue(exhausted["retry_handover"])
        self.assertEqual(exhausted["voice"], [{**voice, "language": "en"}])
        room = self.preview(version, "room", reply="not a listed room")
        self.assertEqual(room["stage"], "handover")
        self.assertEqual(room["voice"][0]["text"], "Reception will help.")
        self.assertEqual(exhausted["decisions"], [
            ("guests", "retry", "guests"), ("guests", "retry_exhausted", "handover"),
        ])
        self.assertFalse(StaffHandover.objects.exists())
        self.assertFalse(Booking.objects.exists())
        self.assertFalse(BookingConfirmation.objects.exists())

    def test_browser_retry_handover_uses_pinned_wording_from_the_original_step_on_resume(self):
        message = "Reception can help with your departure date."
        shared = self.make_version("en", "shared", {
            "check_out": {"retry_limit": 1, "retry_limit_handover_chat_text": message},
            "guests": {"retry_limit_handover_chat_text": "Reception can help with your guest count."},
        }, (("check_out", "retry_exhausted", "handover"),))
        ScenarioVersion.objects.filter(pk=shared.pk).update(published_at=timezone.now())
        version = self.make_version("en", "chat", base_version=shared)
        fallback = self.preview(version, "arrival_chat_timeout")
        self.assertNotEqual(fallback["chat"], message)
        preview = self.preview(version, "check_out", reply="unclear departure")
        self.assertEqual(preview["chat"], message)
        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        self.assertIn(message, "\n".join(review.diff))
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        guest = Client()

        def post(**payload):
            response = guest.post(
                reverse("reception-message"), {"language": "en", **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        arrival = post(reset=True)
        departure = post(revision=arrival["revision"], message="tomorrow")
        self.assertEqual(departure["stage"], "check_out")
        exhausted = post(revision=departure["revision"], message="unclear departure")
        self.assertEqual((exhausted["stage"], exhausted["reply"]), ("handover", message))
        self.assertEqual(post(start=True, resume=True)["reply"], message)
        self.assertFalse(StaffHandover.objects.get().messages.exists())

    @patch("django.utils.timezone.localdate", return_value=date(2030, 1, 1))
    def test_quote_retry_preserves_quote_values_and_falls_back_to_the_primary_prompt(self, _today):
        primary = "Review {room} from {check_in} to {check_out} for {guests}."
        retry = "Confirm or decline {room} from {check_in} to {check_out} for {guests}."
        version = self.make_version("en", "chat", {"confirm": {"chat_text": primary}})
        before = self.preview(version, "confirm", reply="maybe")
        self.assertIn("Review Demo Double", before["chat"])
        step = version.steps.get(key="confirm")
        step.configuration["quote_retry_chat_text"] = retry
        step.save(update_fields=["configuration"])
        preview = self.preview(version, "confirm", reply="maybe")
        self.assertEqual(preview["decisions"], [("confirm", "retry", "confirm")])
        self.assertEqual(preview["chat"], before["chat"].replace("Review", "Confirm or decline"))
        self.assertEqual(self.preview(version, "confirm", reply="yes")["stage"], "delivery")
        self.assertEqual(self.preview(version, "confirm", reply="no")["stage"], "cancelled")

        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        self.assertIn("Confirm or decline", "\n".join(review.diff))
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        room = Room.objects.create(code="Demo Double", capacity=2)
        Price.objects.create(room=room, nightly_rate=120)

        def turn(**payload):
            response = self.client.post(
                reverse("reception-message"), {"language": "en", **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        quote = turn(reset=True)
        for reply in ("tomorrow for two nights", "2", "1"):
            quote = turn(revision=quote["revision"], message=reply)
        self.assertEqual((quote["stage"], quote["reply"]), ("confirm", before["chat"]))
        invalid = turn(revision=quote["revision"], message="maybe")
        self.assertEqual((invalid["stage"], invalid["reply"]), ("confirm", preview["chat"]))
        self.assertEqual(invalid["booking_summary"], quote["booking_summary"])
        self.assertFalse(Booking.objects.exists())

    def test_room_and_contact_retries_keep_bound_options_and_contact_readback(self):
        version = self.make_version("en", "chat", {
            "room": {"room_retry_chat_text": "Please select one: {options}.",
                     "option_chat_text": "{room} for {total} PLN"},
            "contact_confirm": {"confirm_email_chat_text": "Recheck {contact}.",
                                "sms_review_retry_chat_text": "Confirm your number {contact}."},
        })
        room = self.preview(version, "room", reply="not listed")
        self.assertEqual(room["decisions"], [("room", "retry", "room")])
        self.assertIn("Demo Double for 240", room["chat"])
        self.assertIn("Demo Family for 400", room["chat"])
        email = self.preview(version, "confirm_email", reply="maybe")
        sms = self.preview(version, "confirm_sms", reply="maybe")
        self.assertEqual(email["chat"], "Recheck guest@example.com.")
        self.assertIn("Confirm your number", sms["chat"])
        self.assertEqual(sms["decisions"], [("contact_confirm", "retry", "contact_confirm")])
        self.assertFalse(Booking.objects.exists())

        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        for code, amount in (("Demo Double", 120), ("Demo Family", 200)):
            offered = Room.objects.create(code=code, capacity=2)
            Price.objects.create(room=offered, nightly_rate=amount)

        def turn(**payload):
            response = self.client.post(
                reverse("reception-message"), {"language": "en", **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        result = turn(reset=True)
        for reply in ("tomorrow for two nights", "2", "not listed"):
            result = turn(revision=result["revision"], message=reply)
        self.assertEqual((result["stage"], result["reply"]), ("room", room["chat"]))
        for reply in ("1", "yes", "sms", "+12025550142", "maybe"):
            result = turn(revision=result["revision"], message=reply)
        self.assertEqual((result["stage"], result["reply"]), ("contact_confirm", sms["chat"]))
        self.assertEqual(result["contact_candidate"], "+12025550142")
        self.assertFalse(Booking.objects.exists())

    def test_contact_retry_limit_supersedes_spoken_readback_retry(self):
        wording = {"text": "Please confirm {contact}.", "seconds": 0, "listen": False}
        version = self.make_version("en", "voice", {
            "contact_confirm": {"retry_limit": 2, "email_review_retry_voice_parts": [wording]},
        }, (("contact_confirm", "retry_exhausted", "handover"),))
        first = self.preview(version, "confirm_email", reply="maybe")
        self.assertEqual(first["stage"], "contact_confirm")
        self.assertIn(" at ", first["voice"][0]["text"])
        self.assertNotIn("guest@example.com", first["voice"][0]["text"])
        exhausted = self.preview(version, "confirm_email", reply="maybe", prior_retries=1)
        self.assertEqual(exhausted["stage"], "handover")
        self.assertTrue(exhausted["retry_handover"])
        self.assertNotIn("guest@example.com", exhausted["chat"])

    def test_delivery_retry_uses_the_same_pinned_chat_prompt_in_preview_and_live_turn(self):
        version = self.make_version("en", "chat", {"delivery": {
            "chat_text": "How should we send the confirmation?",
            "delivery_retry_chat_text": "Please answer email or SMS.",
        }})
        step = version.steps.get(key="delivery")
        editor = self.client.get(reverse("admin:reception_scenariostep_change", args=[step.pk]))
        self.assertContains(editor, "Leave blank to use the usual delivery prompt.")
        retry = self.preview(version, "delivery", reply="postcard")
        self.assertEqual(retry["decisions"], [("delivery", "retry", "delivery")])
        self.assertEqual(retry["chat"], "Please answer email or SMS.")

        review = review_scenario_selection(version.scenario_id, version.pk, actor=self.staff, action="publish")
        self.assertIn("Please answer email or SMS.", "\n".join(review.diff))
        publish_scenario_version(
            version.scenario_id, version.pk, actor=self.staff, expected_version_id=review.expected_version_id,
            expected_audit_id=review.expected_audit_id, expected_fingerprint=review.fingerprint,
        )
        room = Room.objects.create(code="DEMO-ROOM", capacity=2)
        Price.objects.create(room=room, nightly_rate=120)

        def turn(**payload):
            response = self.client.post(
                reverse("reception-message"), {"language": "en", **payload}, content_type="application/json",
            )
            self.assertEqual(response.status_code, 200, response.content)
            return response.json()

        result = turn(reset=True)
        for reply in ("tomorrow for two nights", "2", "1", "yes"):
            result = turn(revision=result["revision"], message=reply)
        self.assertEqual(result["stage"], "delivery")
        self.assertEqual(result["reply"], "How should we send the confirmation?")
        result = turn(revision=result["revision"], message="postcard")
        self.assertEqual((result["stage"], result["reply"]), (retry["stage"], retry["chat"]))
        result = turn(revision=result["revision"], message="email")
        self.assertEqual(result["stage"], "email")
        self.assertFalse(BookingConfirmation.objects.exists())

    def test_delivery_retry_voice_wording_falls_back_to_primary_until_configured(self):
        initial = {"text": "Wybierz e-mail lub SMS.", "seconds": 0, "listen": False}
        retry = {**initial, "text": "Powtórz proszę: e-mail lub SMS."}
        version = self.make_version(
            "pl", "voice", {"delivery": {"voice_parts": [initial], "retry_limit": 2}},
            (("delivery", "retry_exhausted", "handover"),),
        )
        step = version.steps.get(key="delivery")
        editor = self.client.get(reverse("admin:reception_scenariostep_change", args=[step.pk]))
        self.assertContains(editor, "Leave every row blank to use the usual delivery prompt.")
        first = self.preview(version, "delivery", reply="pocztówka")
        self.assertEqual(first["voice"], [{**initial, "language": "pl"}])

        step.configuration["delivery_retry_voice_parts"] = [retry]
        step.save(update_fields=["configuration"])
        edited = self.preview(version, "delivery", reply="pocztówka")
        self.assertEqual(edited["voice"], [{**retry, "language": "pl"}])
        self.assertEqual(edited["chat"], first["chat"])
        self.assertEqual(edited["resulting_retry_count"], 1)
        exhausted = self.preview(version, "delivery", reply="pocztówka", prior_retries="1")
        self.assertEqual(exhausted["stage"], "handover")
        self.assertTrue(exhausted["retry_handover"])
        self.assertFalse(StaffHandover.objects.exists())
