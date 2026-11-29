# Session handoff

## Bilingual chat opening reminder

The built-in English and Polish chat openings put the repeated dates prompt
in a separate message after 10 seconds of silence. The guest gets another
response window before the existing idle handover. The Polish language
selection still precedes the arrival prompt.

## Google guest pilot setup in the README

The README links to Google Auth Platform and describes the information needed
to configure guest sign-in. The next action is to confirm the hotel-approved
HTTPS origin and the hotel project's public Web client ID, then run the live
English and Polish pilot. Keep the pilot acceptance gate open until that run.

## Reception keyboard focus

Keyboard focus returns to the first delivery option after changing the
delivery method. Reconnect keeps its retry control focused on failure and
returns focus to the composer after recovery. A control the guest focused
while waiting keeps focus.

Twelve headless Chromium cases passed across English and Polish chat and
voice at mobile viewport width. Independent review passed 13 Django tests
and the JavaScript syntax and whitespace checks.
## Guest booking ownership

New browser conversational bookings link to the verified guest account at
final confirmation. The owner is saved in the booking transaction, and
replaying the same key with a different owner returns a conflict. Existing
bookings are untouched. A linked account is protected from deletion until
an account retention and deletion policy is implemented.

The implementation owner passed 94 focused tests, system checks, and
migration drift checks. Independent review passed 61 focused tests.
The next account increment is a read-only list of stays linked to the
signed-in guest. Historical claims need an approved ownership challenge.

## Room and contact retries, calendar validation, and publication parity

Room and contact confirmation steps can use separate wording and spoken
segments for unrecognized replies. The simulator and live browser render the
same retries with the current room offers and prices or the email or SMS
readback. The configured retry limit still takes precedence.

The browser date picker can display a scenario-specific rejection message for
arrival and departure. The Polish welcome follows the arrival setting. An
invalid selection keeps the current draft and revision, and an unset message
uses the localized default. The status appears in publication review. The
simulator continues to preview replies entered as text or speech.

The publication regression matrix covers English and Polish chat and voice.
An active draft keeps its original version through publication and rollback,
and a fresh draft uses the active selection. Each of the four scopes compares
the live response with the corresponding admin preview.

All 393 Django tests passed before the departure-specific regression was
added. The booking draft suite passed all eight tests with that final case.
Independent review, Django system and migration drift checks, JavaScript
syntax, and diff whitespace checks passed.

The next 0.7 increment covers keyboard focus after changing delivery method
or reconnecting. Optional 0.6 graph steps still need an approved booking action
and acceptance criteria for where staff can place it.

## Guest stay list

The approved Google guest host exposes a bilingual, uncached list of up to
20 stays linked to the signed-in account. It shows room, dates, and booking
reference. The implementation and independent review passed 22 and 18
focused tests, respectively. Hosted checks cover the Nginx route.

## Quote decision retry wording

Staff can set separate chat wording and spoken segments for an unrecognized
quote decision. The retry retains the room, dates, guest count, and price
from the current quote. Blank retry wording inherits the shared setting
when available and falls back to the usual quote prompt. The simulator and
live browser use the approved retry route. Explicit approval, decline, and
retry-limit handover keep their existing behavior.

All 390 Django tests passed, including the owner's 69 focused tests.
Independent review approved the diff after 29 simulator and rendering tests.
Django system and migration drift checks passed.

The next 0.6 action is to audit unrecognized room selection replies for
configurable retry wording that preserves the offered rooms and prices.

## Delivery receipt simulator coverage

The scenario editor already exposes the waiting, pending, unverified,
email sent, SMS sent, and booking reference prompts. The simulator now
also previews pending before the deadline, scheduled SMS retries before
and at the deadline, uncertain submissions, and missing delivery records.
It uses the same receipt logic as live booking with fictional data. Email
previews reject SMS-only statuses.

The implementation owner passed 91 focused tests. Independent review
approved the diff after running 28 simulator and rendering tests. All 389
Django tests passed. Django
system and migration drift checks passed.

The next 0.6 action is to audit browser validation messages for wording that
still falls outside the scenario editor and simulator.

## Guest-requested handover wording

The handover step now has a separate chat message for guests who request
reception from the dedicated voice page. The browser opens the chat composer
and uses the original pinned scenario, with the existing English or Polish
message as the fallback. The simulator previews the same action without
opening a staff thread.

All 387 Django tests passed, along with the system and migration drift
checks. The implementation owner ran 72 focused tests and independent
review ran 28 focused tests. All passed.

The next 0.6 action is to audit delivery receipt wording in the scenario
editor and simulator for provider outcomes that still lack configuration.

## Retry-limit handover wording

Staff can edit the chat wording and spoken segments on the browser step whose
retry limit sends a guest to reception. Live reception and the simulator use
the same pinned step. Reconnecting keeps the wording, and rejected replies
stay out of the staff inbox. Blank fields inherit shared wording for that step
and fall back to the ordinary handover prompt.

The implementation passed 84 focused tests. Independent review approved the
diff and passed 28 focused tests. Django system and migration drift checks
passed. The Windows suite passed 385 of 386 tests and hit the previously
verified intermittent session-expiry failure.

The next 0.6 action is to review configurable wording for guest-requested
browser handover and its simulator coverage.

## Unrecognized arrival handover wording

Staff can edit the chat wording and voice segments for an unrecognized
arrival reply that follows the approved handover route. The live browser
and simulator use the pinned outcome wording. Blank fields inherit available
shared wording and then use the ordinary handover prompt. Replaying a stale
turn leaves the original guest message and staff thread in place.

All 385 Django tests passed, including 83 focused tests. Independent review approved the
diff and passed 27 focused tests. Django system and migration drift checks passed.

The next 0.6 action is to review configurable wording for retry-limit handover
against the supported steps and simulator preview.

## Arrival timeout handover wording

Staff can edit chat wording and spoken segments for the approved browser
arrival timeout route to reception. The live booking and the simulator use
the selected scenario. Each blank field uses available shared timeout wording,
then the usual handover wording. The voice action that continues the booking
in chat still keeps the guest at arrival.

The implementation passed 81 focused tests and independent review approved
the final diff. Django system and migration drift checks passed. The Windows
suite passed 382 of 383 tests. The same intermittent session-expiry failure
also reproduced on an untouched checkout of base commit `9108db0`.

The next 0.6 action is to review wording for the separate unrecognized-arrival
handover route against the approved graph.

## Later browser voice timeouts

Staff can opt into explicit chat guidance after final voice silence from
departure through contact confirmation. The combined reception and dedicated
voice page use the pinned scenario. The simulator previews the usual stop and
the opt-in action. Later silence leaves the booking at the same step and keeps
typed replies available.

All 380 Django tests passed, including 35 focused tests. Independent review
approved the change and passed 22 focused tests. Four simulated browser speech checks
verified the English and Polish default and opt-in messages. Django system
and migration drift checks passed.

The next 0.6 action is to review configurable arrival timeout handover wording
against the approved arrival-to-handover route and its simulator preview.

## Scenario numeric date order

Staff can set day-first or month-first numeric date order on a browser
arrival or departure step. Blank fields use the shared or language setting.
Live bookings and the simulator use the arrival order for Polish welcome
replies and for both dates in a complete stay range. A later departure reply
uses its own step setting. The order applies to built-in guest reply parsing.
Reviewed correction values and inbound phone retain their existing rules.
All 379 Django tests passed, including 80 focused tests. Independent review
passed 60 focused tests and confirmed the final editor help. Django system
and migration drift checks passed.
The next 0.6 action is to audit the remaining configurable timeout and
handover actions against the approved transition graph.

## Delivery choice retry wording

Staff can edit the versioned chat wording and spoken segments for an
unrecognized delivery choice. The live booking flow and simulator use the
same approved retry. Blank fields inherit available shared retry wording or
repeat the usual delivery prompt. Retry-limit handover takes precedence.
All 65 focused tests and 20 independently rerun tests passed. Django checks
and migration drift checks passed. The 377-test Windows run had one session
expiry failure, which also reproduced on the unchanged main branch.
The next 0.6 action is to review a pinned numeric date order setting for
arrival and departure, including simulator parity and Polish welcome replies.

## Scenario simulator reply input modes

Staff can preview typed replies with voice off, typed or edited replies with
voice active, and unedited microphone transcripts. Corrections use the same
source scopes as live browser turns. The selected scenario supplies prompts
and policies, and the default mode follows its channel. Independent review
approved the change and passed all 18 simulator, editor, and rendering tests.
The next 0.6 action is to check remaining parser, validation, and timeout
controls against the phased roadmap before release verification.

## Scenario simulator final voice silence

Staff can preview final browser voice silence from departure through contact
review using fictional booking state. The preview keeps the same booking step
and chat prompt and shows configured silence seconds when present. It runs no
booking transition and writes no booking, delivery, or handover records.
Independent review approved the change and all nine simulator tests passed.
The next 0.6 action is to review the remaining parser and timeout controls
against the scenario roadmap before release verification.

## Scenario simulator room and contact corrections

Staff can preview fictional corrections for room selection, email entry, and
phone entry from the scenario flow overview. The preview uses the selected
scenario's parser policy and the existing correction safeguards, with fictional
room offers. It reads no stored samples, saves no correction and calls no provider.
Independent review and all 23 focused simulator and parser tests passed.

## Windows replacement rehearsal readiness

The Windows snapshot on 26 November identified the same Intel MacBook as the
original baseline. Docker answered the read-only inventory probe. The local
replacement readiness check measured 15 MiB of available memory and refused
the run below its 2 GiB threshold. The [readings and commands](windows-hardware-inventory.md)
document the snapshot. A quiet isolated replacement target remains necessary.

## Replacement timing evidence

The hosted Checks workflow uploads a 14-day JSON artifact with the four
replacement rehearsal durations after successful cleanup. Local callers can
save the same fields to a new file with the optional timing output flag.
Seven focused cases passed, including cleanup failure and existing file refusal.
The first hosted log showed 9.44 seconds before cleanup. Full separate-host
recovery remains open.

## Replacement-stack phase timing

A successful disposable replacement rehearsal reports the restore, cached
container launch through readiness, and functional probe durations after
cleanup. The total also covers fixture setup and the final source checksum
check. The [measurement boundaries](replacement-stack-rehearsal.md) exclude
image pulls and off-host cutover. Independent review and all five focused
scenarios passed. The separate-host recovery gate remains open.

## Replacement-stack snapshot verification

The disposable replacement-stack runner passes the source snapshot SHA-256 to
the recovery verifier before promoting the restored database. It rechecks the
snapshot after web and bilingual speech probes. The hosted rehearsal uses a web
image built from the current revision. Independent review passed four focused
runner scenarios and four recovery tests. Separate-host acceptance requires
an isolated replacement target.

## Recorded English parser rehearsal fixture

The browser harness accepts an independently recorded fictional English WAV
for both noisy transcript comparisons. Hosted checks still use Piper by
default. Two focused tests cover WAV preparation and invalid input.
The [local procedure](parser-accuracy-rehearsal.md#independently-recorded-english-fixture)
uses a fresh disposable Compose fixture. Collecting and replaying an independent
English clip and testing a physical microphone remain open.

## Sustained routed pilot benchmark

The mixed-load runner supports a ten-minute routed pilot profile with bounded
CPU and memory, fictional bookings, bilingual speech, and production health
monitoring. The 19 November ARM64 run completed 188 fictional bookings and
all 1,259 production health samples succeeded. The staging resources were
removed. The [runbook and results](routed-pilot-mixed-load.md) record the workload
and limits. Independent review and all four benchmark unit tests passed. Physical microphone and full replacement-host recovery remain open.

## Off-host snapshot checksum check

The disposable recovery verifier accepts an optional source SHA-256. It checks
the transferred snapshot before creating the restore copy and checks the source
again after verification. It rejects companion WAL and rollback journals and
uses immutable SQLite source reads in checksum mode. Independent review
confirmed that the installed SQLite build excludes WAL-only rows from these
reads and passed all four recovery tests on Windows. The report omits the digest. Full replacement-host
recovery still needs an isolated staging target.

## Required staff role audit

Deployment scripts can require selected groups with repeatable `--require`
flags on `check_staff_role_groups`. The command prints its redacted report and
returns a nonzero status if a required group's grants differ or the group is
missing. All 20 focused role tests passed. Actual deployment provisioning and
account assignment remain explicit operations.

## Staff group audit

The read-only `check_staff_role_groups` command checks the seven built-in
groups against the same grant definitions used to provision them. It reports
missing groups and counts of missing or extra permissions. All 17 focused role
tests passed. Provisioning and account assignment remain explicit operations.

## Separate speech action groups

The optional `setup_speech_switch_group` and `setup_speech_recovery_group`
commands provision independently assignable action permissions. Staff using
either action also need speech monitoring access and the corresponding feature
flag. All 30 focused tests passed with controller doubles. Live dispatch and
production group assignment remain separate operational steps.

## Scenario publisher group

The optional `setup_scenario_publisher_group` command provisions graph review,
publication and rollback access in the private admin. Publishers follow the
existing signed review and confirmation flow, which records the staff account
in the publication history. Draft editing requires separate permissions.
All 14 staff role tests passed with no migration drift. Next, verify the
separate speech switch and recovery permission assignments.

## Speech operator monitoring group

The optional `setup_speech_operator_group` command provisions read-only access
to private speech plans, preflight, inventory, transition previews and status.
Switching, recovery and plan changes still require separate permissions. All 12
staff role tests passed. The group requires explicit setup and member assignment.

## Scenario editor group

The optional `setup_scenario_editor_group` command provisions private draft
authoring and graph inspection. Publishing and rollback require separate
permission. Existing staff accounts need explicit group assignment. All 10 role
tests passed with no migration drift. Infrastructure operator access remains open.

## Parser reviewer group

The optional `setup_parser_reviewer_group` command provisions permission to
view and correct parser samples in the private admin. The group requires
explicit provisioning and member assignment. All 22 role and parser tests
passed with no migration drift. Scenario and infrastructure roles remain open.

## Reception staff group

The optional `setup_reception_staff_group` command provisions handover access
and read-only booking and confirmation access. Existing user memberships and
staff flags are untouched. The command refuses a conflicting same-named group.
All 22 focused tests passed with no migration drift. The group requires explicit
provisioning and member assignment. See [reception access](reception-staff-role.md).

## Loopback SMTP confirmation verification

The real Django SMTP backend sends fictional English and Polish confirmations
to a disposable loopback receiver. The test checks envelope recipients, MIME
content, persisted acceptance and duplicate suppression across worker runs.
It passed independently on Windows. Authenticated SMTP and receipt in a
controlled external inbox remain staging checks.

## SMS confirmation retry after worker restart

A disposable SQLite test runs the confirmation worker in three separate
processes. The first records a simulated Twilio rate limit and schedules a
retry. The next process skips the attempt before its due time, then submits it
once. The final process leaves the accepted confirmation untouched. Live
receipt verification still needs a controlled staging recipient.

## Bounded SMS confirmation retry

The confirmation worker can schedule one retry for a new Twilio HTTP 429 with
error code 20429. Migration 0005 persists the attempt count and retry window.
The worker claims the retry atomically and never resumes an interrupted claim.
The private admin shows the retry status and timing. The flag defaults off.
All 61 focused tests passed with no migration drift. Next, verify actual receipt
with a controlled staging recipient before enabling production retries.

## Confirmation retry policy

The [retry policy](delivery-retry-policy.md) records the evidence behind each
existing outcome and limits the first planned retry to a newly observed Twilio
HTTP 429 with error code 20429. The plan requires a persisted retry budget,
conditional claims and crash verification. Next, implement and test those
transitions using provider doubles. All 41 configuration, confirmation and
telephony tests passed. Live receipt and transfer remain open.

## Required delivery configuration

Staging scripts can pass `--require email`, `--require sms` or
`--require transfer` to `check_delivery_configuration`. Only the capabilities
required for that process affect the exit status. The report remains redacted.
All 41 focused configuration, confirmation and telephony tests passed. Live
receipt and transfer checks still need controlled staging destinations.

## Confirmation attempts awaiting review

The private confirmation list can filter sending attempts claimed at least
five minutes ago. The age threshold flags attempts for investigation while the
provider outcome remains unknown. The filter combines with method, language,
status and search. All 15 focused operations-admin and confirmation tests
passed with no migration drift. Live receipt and transfer checks still need staging.

## Confirmation queue summary

The private booking confirmation list shows Email and SMS counts across each
submission status. The summary covers all matches for the active filters and
search, across pages. It runs one aggregate query and shows no recipient data.
All 14 focused operations-admin and confirmation tests passed with no migration
drift. Live receipt and transfer checks still need controlled staging destinations.

## Delivery configuration check

`check_delivery_configuration` reports the SMTP sender, SMS sender and staff
transfer destination configuration loaded by the current Django process. The
command omits settings values and performs no database or provider calls. The
staging runbook shows where to run it for each service. All 37 focused tests
passed with no migration drift. Live receipt and transfer checks remain open.

## Confirmation submission outcome logs

The confirmation worker emits `booking_confirmation_submission` after a
submission outcome commits. The event contains fixed method, language and
outcome labels. All 40 focused confirmation, operations-admin and telephony
tests passed, including rollback suppression and duplicate worker runs. Live
receipt and transfer verification still need controlled staging destinations.

## Controlled delivery and transfer verification

The [delivery verification runbook](delivery-verification.md) defines staging
checks for matching email and SMS receipts and answered staff transfers with
two-way audio in both languages. All 33 confirmation and telephony tests passed
with provider doubles. Live checks still require an isolated staging instance,
authorized test destinations and a staffed test queue.

## Confirmation submission triage

The private booking confirmation list groups failed and uncertain submissions
under **Submission review**. The filter combines with method, language and
status. The list explains the difference between provider acceptance and
delivery to the guest, and describes interrupted submissions. All 13 focused
operations-admin and confirmation tests passed with no migration drift. Live
provider checks still need controlled destinations.

## Reception inbox unread filter

Staff can find handovers with or without unread guest messages. The filter
uses the shared read state and combines with assignee, language, closure and
first-response status. All 11 handover tests passed, including the change in
filter results after staff mark a thread as read. No migration is required.

## Reception inbox unread guest messages

The private inbox shows a shared unread guest message count. Staff with handover
change permission can mark the messages shown on a thread as read. Messages
arriving after the page loads remain unread, and older requests cannot move the
read position backward. Migration 0013 starts existing guest messages as unread.
All 16 handover and session continuity tests passed with no migration drift,
including an insert from the previous model against the upgraded database.

## Reception inbox staff assignment

Staff with handover change permission can assign, reassign or clear an owner in
the private admin. The inbox displays and filters by assignee. New assignments
require active staff with handover change permission. Existing assignments can
be retained after an account is deactivated or loses that permission. Migration
0012 makes the field optional, so older handovers start unassigned. Staff
assignment stays in admin. Unread tracking is the next inbox improvement.
All nine handover tests passed, including the guest payload and permission checks.

## Reception inbox first response filter

The staff handover list filters by first response status alongside language and
closure. Awaiting reply covers open threads without a staff reply, Replied
covers any thread with a staff reply, and Closed without reply covers unanswered
closed threads. The filter uses existing handover and message records. Staff
assignment and unread tracking remain open.
All eight handover tests passed. Django reported no migration changes.

## Reception inbox first staff response

The staff handover list and detail show the elapsed time from opening the
handover to the first staff message. Open and closed handovers without a staff
reply have separate labels. The admin reads the earliest staff timestamp in its
existing list query, so the measure covers older threads and needs no migration
or new guest data. This measures the first recorded web handover reply. Live
delivery and phone transfer checks still require configured destinations.
All seven handover tests passed, and Django reported no migration changes.

## Observed English voice wording

The [hosted comparison](https://github.com/michalfrackowiak/hotel-ai/actions/runs/45494491981/job/138801232687)
recognized `to guess` in both English synthetic microphone drafts. The baseline
left the guest count empty. The voice correction recovered the intended count
of two and emitted one committed event. The same text in chat still required a
guest count while the voice rule was active. Both chat corrections, all four
clear controls and the Polish voice correction passed. The original English
`two guess` comparison and its chat-to-voice probe remain indeterminate.
All 15 focused parser tests passed locally. Next, use an independently recorded
fictional English clip on an isolated staging target and run the physical
microphone rehearsal. Guest-confirmed accuracy remains open.

## Hosted browser parser rehearsal

The Checks workflow runs the fictional English and Polish parser rehearsal in
headless Chromium on a separate Ubuntu 24.04 runner with a disposable Compose
stack. Piper generates the
WAV fixtures, Chromium captures them through a simulated microphone, and Vosk
produces the review transcript. The harness checks typed parser corrections,
clear replies, exact voice matches and committed correction events. A mismatch
leaves the corresponding voice comparison indeterminate. Physical microphone
checks and guest-confirmed accuracy remain open.

The [first successful hosted run](https://github.com/michalfrackowiak/hotel-ai/actions/runs/45492010347/job/138792511805)
passed both typed chat corrections and all four clear controls. Polish voice
applied the exact correction and both Polish channel isolation checks passed.
The English noisy voice transcript differed from the fixture, leaving its
exact correction and the English chat-to-voice isolation probe indeterminate.
Next, reproduce the English mismatch with an independently recorded fictional
clip and run an adapted comparison separately if the observed wording is stable.

## Browser parser rehearsal preflight

A loopback Django instance used a fresh seeded SQLite database and fictional
inputs. Cached Piper and Vosk containers exposed only loopback ports. Direct
Vosk recognition of the first English synthetic WAV returned wording different
from the planned noisy transcript. The clear English control returned the
expected wording. The Polish synthesis request timed out on the local host.
The Chromium launch and headless retry produced no page request before the
local attempt ended. Docker Desktop returned an API error during teardown, so
removal of the two disposable containers remains unverified. All browser cases
remain unmeasured. On a quiet isolated staging host, preflight the WAVs and run
the documented chat and voice comparisons with fresh drafts. Record a mismatch
as indeterminate and report an adapted transcript comparison separately.

All 15 focused parser tests passed. A later check confirmed removal of the
temporary fixture files and the disposable Vosk container.

## Parser accuracy rehearsal

The [rehearsal protocol](parser-accuracy-rehearsal.md) defines four fictional
guest-count comparisons against intent recorded before each trial. A disposable
Django test client run exercised all four pairs, clear replies, cross-channel
scope and the committed event. All four passed with deterministic transcript
payloads. Next action is to run the microphone and browser review portions on an
isolated staging target. Guest-confirmed accuracy remains open.

All 15 focused parser tests passed. The broader local Windows run passed 201 of
202 reception and telephony tests. The speech traffic slot drain test also
failed when rerun on its own.

## Live parser correction usage

A committed booking turn emits a bounded event when an exact reviewed correction
changes the result. The event reports language, source, booking step and whether
a result was present before correction. All 202 reception and telephony tests passed.
The event measures correction use. Guest-confirmed
accuracy remains open.

Separate-host recovery still requires a staging target.


## Fictional correction effectiveness

The admin date replay summarizes baseline and proposed matches, improvements
and regressions for the selected language's fictional corpus. These counts
measure the submitted replay. Live correction effectiveness remains open.

Separate-host recovery still requires a staging target.


## Fictional parser regression replay

Private parser date preview can replay fictional examples against a proposed
exact correction. It compares expected, built-in and effective results and
exercises chat and voice scope independently. The replay does not read
training samples or save changes. All 174 reception tests passed.

Next parser training increment: track correction effectiveness. Separate-host
recovery still requires a staging target.


## Parser correction conflicts

The private training admin identifies conflicts among enabled, unexpired
corrections for the same exact input, language, source and step. A conflict
keeps the built-in parser in control. All 22 focused admin, training and
review tests passed and Django reported no migration drift.

Next parser training increment: fictional regression replay. Separate-host
recovery still requires a staging target.


## Exact parser correction controls

Staff can pause an exact correction without deleting the reviewed sample. Disabled
corrections are excluded from runtime matches and conflicts. Existing corrections
start enabled.

Next parser training increment: expose conflicts and effective rule status in
admin. Separate-host recovery still requires a staging target.


## Booking date arithmetic limits

A stay duration that exceeds the supported calendar leaves a valid arrival
available in English and Polish. Two bilingual baseline cases reproduced the
loss of arrival. All 26 focused parser and admin preview tests passed.

Separate-host recovery still requires a staging target.


## Fractional relative-date offsets

The built-in English and Polish parser rejects fractional relative-date
expressions instead of extracting a calendar date from their digits.
Whole-day and whole-week offsets remain supported.

Separate-host recovery still requires a staging target.


## Yearless checkout inference

English and Polish checkout replies infer the year from the recorded arrival
when both dates fall in the same month, matching complete stay ranges. A yearless checkout
earlier in the arrival month still requires correction through booking
validation. Relative expressions keep using the conversation date.

Next parser audit: relative expression boundaries. Separate-host recovery still
requires a staging target.


## Bilingual date configuration boundaries

The date parser audit covers each numeric format switch in English and Polish
direct replies, embedded dates and stay ranges. Admin help explains the
separate ISO and localized dash settings and the scope of the numeric format
switches.

Next parser audit: same-month rollover. Separate-host recovery still requires
a staging target.


## Bilingual month abbreviations

The booking date parser recognizes common English and Polish month abbreviations
in standalone replies and dates inside stay ranges. It validates these dates
with the same calendar rules as full month names. All eight new positive cases
failed on the baseline and all 18 focused tests passed with the change.

Next parser audit: date configuration boundaries. Separate-host recovery still
requires a staging target.


## Bilingual named-date years

Embedded named dates now retain malformed explicit years for validation, so a
date like June 21 027 cannot silently become a yearless arrival. Polish replies
can include the year suffix r. and named dates followed by a stay duration
remain supported. The 16 focused stay-parser and admin preview tests passed.

Next parser audit: month abbreviations and configuration boundaries. The
replacement-host rehearsal still requires a staging target.


## Bilingual numeric date widths

The date parser now validates numeric component widths by format. The bilingual
regression cases cover direct replies and fragments inside booking sentences.
Twelve regression subcases failed before the fix. All 18 focused parser tests
passed after the fix. Independent review found a malformed-range case that could mistake departure for arrival. The added range regression passed with all 155 reception tests.
Keep auditing named dates and date configuration boundaries. The separate
replacement-host rehearsal still requires a staging target.


## Disposable replacement dispatch rehearsal

The hosted fixture checks restored switch and recovery retries with dispatch disabled
and again with both flags enabled under a fresh generation. Two new English TTS switches
exercise the replacement standby and restore the original route assignments at revision 6.
The fixture checks the two journal outcomes, the replacement worker states and the
original source evidence. Signed preview rejection remains covered by focused Django tests.

Next action is acceptance on a separately provisioned replacement host with fresh worker
approvals, credentialed TLS and DNS checks, and measured recovery. Keep dispatch off
during operational recovery.

## Restored admin request fencing

Django binds signed switch and recovery previews and saved requests to the configured
dispatch generation. Older rows stay available for audit, and do not block new readiness
reviews. A stale request is refused before contacting the controller. Empty configuration
preserves legacy behavior. See [fencing during recovery](routed-replacement-recovery.md#fence-restored-admin-requests).

All 26 focused admin tests and six Compose checks passed. Django system and migration
drift checks passed. Independent review confirmed stale preview and saved request coverage.

Next action is validating the configuration and the stale and fresh request paths with a
freshly provisioned replacement host. Production TLS, DNS, and measured recovery remain
open. Keep both dispatch flags off during recovery.

## Fresh routed replacement workers

The hosted fixture prepares and boots the restored routes with fresh container and bridge
identities under the saved provider names. It verifies the replacement approvals, starts
only the selected workers, and preserves the original stopped containers for the fixed
endpoint rollback. No production Docker resources participate.

All 25 focused WSL controller tests and the compile and whitespace checks passed.

Next action is a quiet replacement-host acceptance run. Production TLS, DNS and elapsed
recovery measurements remain open, as does stale-request fencing before dispatch can be
re-enabled. See [disposable boot rehearsal](routed-replacement-recovery.md#disposable-boot-rehearsal).

## Disposable routed replacement boot

Hosted native Linux stages the replacement pair at revision 4 from a disposable archived
source, checks the preserved hashes and both audit histories, and boots only workers
selected by the saved routes. Django reopens both fictional drafts and exercises Piper
and Vosk in English and Polish. Restored switch and recovery POSTs with valid CSRF
are refused while dispatch is disabled. The fixture checks the worker states and
controller revision again after those requests.

All 14 focused WSL tests and two Django admin permission tests passed locally.

The fixture reuses its approved worker identities. Next action is a replacement-host
acceptance run with newly provisioned and approved workers. Keep dispatch disabled
until restored request IDs have been fenced and verified. TLS, DNS and elapsed recovery
verification remain open. See [disposable boot rehearsal](routed-replacement-recovery.md#disposable-boot-rehearsal).

## Offline routed replacement preparation

The preparation command validates the source evidence, checks the stopped replacement
workers against the reviewed manifest, and stages a private traffic store and journal at
the saved revision. The new journal starts a separate history. A recovery record links
the new generation to independently retained source evidence and replacement identities.
The command leaves the workers stopped and the manifest unpublished. See [offline
preparation](routed-replacement-recovery.md#run-offline-preparation).

All eight focused tests passed on the Ubuntu WSL filesystem, including reopening revision
7 with mixed routes, rejected worker checks, exclusivity and the initializer regressions.

Next action is an isolated boot and stale-request rehearsal using the staged generation.
Check all four readiness paths, preserve the original history, and confirm that old
requests cannot change the routes or workers. Credentialed recovery remains open.

## Offline routed recovery evidence validator

The offline validator checks the trusted capture hashes, source traffic identity and
journal binding, SQLite integrity, route and revision agreement, and settled work.
The result reports the revision, four route selections and audit counts without opening
a listener, contacting workers or creating replacement stores. Source custody and
fencing are operator prerequisites. See [validator usage](routed-replacement-recovery.md#validate-the-captured-evidence).

All five validator tests, 27 routed controller tests and seven journal tests passed locally.
Independent review approved and verified that bypassing the source binding fails the refusal tests.

Next action is preparing a new private store generation from verified evidence and
verified stopped replacement workers. A disposable boot and stale request replay test
must precede credentialed replacement-host recovery.

## Offline routed recovery design

The [replacement recovery runbook](routed-replacement-recovery.md) defines source
fencing and evidence capture, matched route and journal checks, replacement worker
verification, an audited new store generation, and bilingual boot and rollback gates.
The original journal remains archived and its operation IDs stay fenced from the
new runtime. The procedure is a design for implementation and disposable validation.

Next action is the offline source evidence validator. Exercise a nonzero saved
revision, mixed route selections and completed audit records. Refuse unsettled work
or a provenance mismatch before building a replacement pair. Production cutover,
TLS, DNS and measured recovery remain pending.


## Routed speech state on a replacement filesystem

The disposable controller test verified that startup refuses byte-identical copies of the
traffic and journal databases even when the replacement configuration recognizes both new
file identities. The original pair started with its selected routes. Refused startup did
not inspect, start, stop or probe workers, and all four database files kept their contents.
The local focused runtime suite passed with two existing Linux-only skips. Hosted Linux
exercises the replacement manifest and its disposable Unix socket.

Next action is an offline recovery design that preserves audit evidence and verifies the
selected routes with new worker identities. A replacement-host boot and credentialed
TLS, DNS and timing checks remain open. See [the recovery boundary](replacement-stack-rehearsal.md#routed-speech-state-on-a-replacement-filesystem).


## Replacement-stack recovery rehearsal

The Windows x86-64 builds and fictional SQLite restore passed, including 37 tables, migration
compatibility and booking replay. Gunicorn started. Low Windows memory interrupted the
simultaneous HTTP and speech checks. The fixture now checks for 2 GiB of available Windows
memory before setup and before starting workers. Hosted CI runs the complete fixture on Linux.
The previous real off-host database-only drill is recorded separately.

Next action is a full run on a quiet replacement host with enough memory and then a
credentialed recovery window to check routed state, TLS, DNS and recovery time.
See [replacement-stack checks](replacement-stack-rehearsal.md).


## Voice receptionist handover

The dedicated voice page offers a bilingual **Message reception** button before booking. It stops playback and releases the microphone, then moves focus to the typed composer for the existing staff inbox. Staff reply and close the thread through the existing admin workflow. The guest can switch to chat and resume the same thread.

The action uses the current conversation revision and creates the thread in the same transaction. It clears the unconfirmed booking draft and sends only messages the guest explicitly types and submits. It remains unavailable during pending delivery and after completion.

Twelve focused Django tests passed, including bilingual handover, replay rejection, protected stages and resume in chat. JavaScript syntax, Django system and migration checks passed.

Production deployed PR [#90](https://github.com/michalfrackowiak/hotel-ai/pull/90) on 2026-11-23
at revision `7522a825ba2765c7eb731815965d70d15e6d0054` with ARM64 image
`sha256:f7c2aeb0832ea1c10358811909eeba35b2d708557f61852d5272ea63848edc84`.
All 12 isolated ARM64 tests passed. The rollout verified a SQLite backup and rollback image, and exercised
Piper and Vosk in English and Polish. Both workers kept their container identities and start times.
Public HTTPS checks passed for all three reception pages in both languages, the voice-only receptionist control,
versioned assets, health and the admin login page. The isolated tests exercised handover writes.
The root-only backup and rollout evidence are in `/var/lib/hotel-ai-speech/operator/scenario-release.VYWIC2aE`.

## Reception session continuity

Booking drafts, pending delivery receipts and staff conversations use a database identifier carried in the
server-side browser session. The migration preserves existing identifiers and child records. Rotating
the session can retain the identifier for the new session and invalidate the old browser cookie.
Reception enforces the draft expiry on access. Running `python manage.py clearsessions`
also removes a batch of up to 200 expired reception conversations and their dependent staff records.
Run the command often enough to clear the host's expired draft backlog.

The migration has a forward-only data step. Before rollout, take a verified SQLite backup and exercise
the previous image on a disposable migrated copy. On a fictional file-backed database the prior
application resumed and advanced bilingual drafts and wrote new rows after migration. The candidate
retained these active rows during cleanup. Independent replay also confirmed an existing handover and
its guest and staff messages survive migration and rotation. The previous application can resume
conversations under their original sessions. A later rollout that rotates production sessions for sign-in
needs its own rollback plan.

All 174 reception and telephony tests passed, together with the Django system, migration drift and whitespace
checks. The tests cover credential-session rotation with a fictional account and a speech response that reaches
its expiry while synthesis is in progress. [PR #92](https://github.com/michalfrackowiak/hotel-ai/pull/92)

Production deployed PR #92 on 2026-11-23 at revision `6fa024ff620c5491d576c7314464d75f1a4e40b3`
with ARM64 image `sha256:26fed18b19854c37d465ef4abacfac4c89ad87873b04e961cc98cfdee787f3dc`.
All 21 focused ARM64 tests passed. The actual previous production image created, resumed and advanced
fictional bilingual drafts on disposable SQLite before and after migration. Candidate cleanup preserved
the active drafts, and SQLite integrity and foreign-key checks passed. The live backup and rollback
verification are retained in `/var/lib/hotel-ai-speech/operator/scenario-release.5d9U0ck1`.
Production migration 0010 is applied. Public health, admin login, and the bilingual reception routes passed.
English and Polish Piper and Vosk checks passed. Both workers retained their container identities and start times.

Expiry is enforced on access. Production currently schedules parser sample expiry only. Scheduling
`clearsessions` for physical cleanup of expired reception records remains pending.

The next implementation increment is optional Google credential verification and new or returning guest
sessions with a test verifier. Bind any active legacy draft before rotating its session, including when
the guest signs in before the reception page starts its conversation. The approved hostname and Google web client remain pending for live sign-in.

## Google guest sign-in backend

The feature requires `HOTEL_GOOGLE_GUEST_SIGNIN_ENABLED=1`, a Google web client ID in
`HOTEL_GOOGLE_CLIENT_ID` and the pilot hostname in `HOTEL_GOOGLE_GUEST_HOST`. Keep it disabled until the public configuration and browser pilot are ready.
Django verifies Google credentials, maps the validated subject to a guest account, and keeps guest
identity in server-side session data. The guest account has no Django staff credentials or email link.

The GIS popup client posts to `/guest/google/nonce/` for its client ID and short-lived nonce. It sends
`{"credential":"…"}` to `/guest/google/sign-in/` with Django's CSRF header. After sign-in, reload the current reception page so its form and scripts
use the rotated CSRF token. For public exposure, add route-specific limits for nonce issuance and
credential checks. `GET /guest/session/` reports guest sign-in status and
`POST /guest/sign-out/` clears the guest session. Sign-in preserves the guest's active reception draft
on first login or return to the same account. An account change or sign-out clears the association.

With the feature disabled, deployment can apply the new guest-account tables before the browser pilot.
After sign-in is enabled, plan rollback around rotated guest sessions and any challenges linked to Django
sessions. Keep a release that supports the guest account and challenge tables as the rollback target.

Twelve focused tests passed, including RSA signature verification with a fictional certificate, invalid issuer,
audience and expiry, concurrent nonce consumption, CSRF rotation, staff isolation and draft continuity.
An existing guest can still sign out after sign-in is disabled.

Production deployed PR #93 on 2026-11-23 at revision `86910d7fa8235e6118b443474a3dc2c18992fa7b`
with ARM64 image `sha256:893c74d18f3cc83843dd201219103412438c154df464f8bf6de78257a3dd229a`.
All 23 focused ARM64 tests passed. On disposable migrated SQLite, the previous production image resumed
and updated bilingual drafts and deleted sessions. The candidate rejected guest requests while disabled.
The live backup and rollback checks are retained in `/var/lib/hotel-ai-speech/operator/scenario-release.P7OBGOlA`.

Live Django reports Google sign-in disabled and both guest tables are empty. External HTTPS returned 404
for all four guest routes. The bilingual reception pages, admin login, web health, and Piper and Vosk
checks passed. Both speech workers retained their container identities and start times.

Next increment is an explicit bilingual Google button and browser pilot with the approved HTTPS hostname
and Google project. The production Nginx route list, public account UI and booking ownership are separate
increments. Follow the [Google readiness report](google-guest-signin-readiness.md) for rollout.

## Google guest sign-in controls

The reception pages offer an optional Google button and sign-out control in English and Polish when
guest sign-in is enabled and a web client ID is configured. The browser uses the Google Identity Services
popup and sends its credential to Django with the current CSRF token. On successful sign-in it reloads
the current reception view with the rotated token and resumes a preserved draft. Sign-out starts a
fresh anonymous session.

All 31 focused Django tests passed, with no migration drift. JavaScript syntax and whitespace checks passed.

Production deployment, 24 November 2026 (Europe/Warsaw). Build `05545ee` is live on ARM64
with Google guest sign-in disabled. All 31 focused tests passed in the isolated release image.
The pre-deploy SQLite backup passed the restore drill and the prior image read the disposable
copy. The root-only release evidence is in
`/var/lib/hotel-ai-speech/operator/scenario-release.JZmznD0p`.

Public HTTPS checks passed for the combined, chat and voice pages in both languages, their
versioned assets and response headers, health and admin login. Guest routes returned 404,
and the Google controls and script were absent. Both guest tables were empty. Piper and
Vosk passed bilingual smoke checks with the existing worker containers. The web container
was healthy and the Nginx reception configuration matched the reviewed checksum.

Before a live pilot, register the exact HTTPS origin in the Google web client, publish the agreed
privacy information and expose only the required guest paths with request limits. Verify actual Google
popup behavior in the supported browsers, including browser privacy settings and the page's CSP and
opener policy. Keep anonymous voice and chat available throughout. See [Google setup](https://developers.google.com/identity/gsi/web/guides/get-google-api-clientid)
and the [readiness report](google-guest-signin-readiness.md).

## Google guest pilot routing

The pilot Nginx snippet exposes four exact guest account routes with a shared per-IP rate limit
and a 4,224-byte body cap. Django requires the configured pilot hostname before enabling
Google controls or processing guest account requests. Existing IP virtual host configuration
is untouched. The isolated Nginx Docker check passed host and path isolation, upstream
forwarding, body size and rate-limit cases, and remained able to forward chat and voice.
Independent review approved after 32 focused Django tests and a repeat of the Nginx check.
Django system, migration drift, Compose configuration and whitespace checks passed.

Next action is getting the hotel-approved HTTPS hostname and Google web client, then running
the real bilingual browser pilot. See [pilot proxy configuration](google-guest-signin-readiness.md#pilot-proxy-configuration).

## Google guest sign-in readiness

The production TLS certificate identifies the public IP. A read-only check confirmed the IP in the certificate's
subject alternative name. The planned sign-in setup uses an HTTPS hostname under a hotel-controlled domain
and a separate Google Auth Platform web client. The [readiness report](google-guest-signin-readiness.md)
documents provider registration, session and booking continuity checks, and a staged pilot.

Next action is to identify the approved hostname and the hotel-owned Google Cloud project. Hostname approval,
DNS control and a configured web client remain pending for live sign-in. The integration can be developed
behind a disabled-by-default flag with fictional identity responses while that setup is pending.

## Booking summary and date picker

Dedicated chat and voice show the current dates, guest count, room and quoted total as the booking progresses. Guests can return to the relevant prompt to change a detail. Changing the room checks current availability. All edits clear the previous quote approval and contact confirmation and flow through the usual quote and booking steps. The summary excludes contact details and edit actions are limited to unconfirmed drafts.

The native date picker submits explicit dates using the hotel calendar and the pinned scenario’s arrival rules. It pauses the idle booking timeout while open, and on voice it stops playback and microphone capture. Typed dates and spoken answers remain available.

Thirteen focused Django tests passed, as did JavaScript syntax, Django system and migration checks. Independent Chromium completed one fictional booking per language after re-quoting an edit. It also verified mobile keyboard and accessibility behavior, idle timeout suspension, stale approvals, date retention after same-revision reconnect, date clearing after revision changes, and microphone release on the voice page. A Windows reception run passed 137 of 138 tests with the known intermittent speech-drain timing failure in unchanged code.

Production deployed revision `41c37a4` on 23 November 2026. The native ARM64 image passed all 13 draft and mode tests before activation. The booking backup passed checksum, integrity, foreign-key, fictional booking and replay checks. The previous image read the disposable restore. Live English and Polish Piper and Vosk checks passed and both workers retained their container IDs and start times. External HTTPS verified the dedicated booking controls, combined reception, versioned assets, health and admin login. The Nginx guest snippet retained its approved checksum. [PR #89](https://github.com/michalfrackowiak/hotel-ai/pull/89)

The [voice receptionist handover](#voice-receptionist-handover) followed this release.

## Voice answer review

The dedicated voice page puts recognized speech in the existing composer for review before it sends a booking reply. Guests can correct the text, send it unchanged or choose **Say it again** to listen for a fresh answer. Corrections are classified as typed text for parser training. The combined reception keeps its immediate transcription submission, and the chat-only page keeps its typed flow.

The mobile layout keeps the start and stop control prominent and uses a touch-sized repeat button. Instructions and status are available in English and Polish. A draft stays local to the current prompt. It can recover after a failed request and a verified same-prompt reconnect. Switching pages or resetting clears the draft.

The local reception suite passed 132 tests, and JavaScript syntax, Django system and migration checks passed.

Production deployed revision `ecfb48d` on 23 November 2026. Six isolated ARM64 reception tests passed. The booking backup passed checksum, integrity, foreign keys, fictional booking and idempotent replay checks, and the previous image read the disposable restore. Live English and Polish Piper and Vosk checks passed with both speech workers retaining their original container IDs and start times. External HTTPS verified review controls on the voice page in both languages, the combined and chat-only modes, versioned assets, health and admin login. The Nginx snippet retained its approved checksum. Independent Chromium review completed a fictional booking in each language after editing a transcribed date and verified recovery after a failed send. [PR #88](https://github.com/michalfrackowiak/hotel-ai/pull/88)

The [booking summary and date picker](#booking-summary-and-date-picker) followed this release.

## Voice speaking animation

The voice and combined reception pages show a decorative sphere alongside the localized live status. Piper playback reads a short window of the decoded reply at the current playback position to drive its scale. Browser speech uses utterance start, pause, resume and end events. Waiting and listening have static treatments. Ending voice, switching pages or hiding the tab stops the indicator and releases the microphone. The motion preference can change during playback, and guests who request reduced motion still see the state and captions.

The 131 reception tests passed on Windows. Django system and migration checks passed. Independent Chromium tests used a real WAV with quiet and loud sections to check the waveform response, captions, waiting and listening states, booking-mode cancellation, and reduced motion changes without interrupting playback. Browser speech events were controlled by the fixture. Physical microphone and performance checks on the 2019 MacBook remain open.

Production deployed revision `88c54ba` on 23 November 2026. The candidate passed five ARM64 reception tests before activation. The SQLite backup checksum, integrity, foreign keys, fictional booking and idempotent replay passed. The previous image read the disposable restore. Live English and Polish Piper synthesis and Vosk microphone-format and silence checks passed, and both speech workers retained their container IDs and start times. Public HTTPS confirmed the voice indicator and versioned assets on the voice and combined pages, chat-only markup on chat in both languages, health and admin login. The Nginx guest snippet retained its approved checksum. [PR #87](https://github.com/michalfrackowiak/hotel-ai/pull/87)

The [voice answer review](#voice-answer-review) followed this release.

## Guest reception modes

The dedicated `/chat/` and `/voice/` pages use the same session-backed booking draft. Chat offers typed replies and suggestions. Voice retains captions, transcribed replies and typed fallback, and requests microphone access only after the guest starts voice. Leaving the voice page stops playback and releases microphone tracks. The original `/` page retains its combined controls.

A new draft selects the scenario for its entry mode and language. Changing modes resumes the current revision and keeps its original scenario pin. A full page navigation resumes at the current prompt. Earlier message bubbles stay in their original page rather than being copied into browser storage.

Five focused Django tests passed. The full Windows run passed 263 of 264 tests and reproduced the existing recovery-client deadline error. The hosted Linux Django and route smoke steps passed. Nginx syntax validation passed in a disposable container. Independent Chromium review checked English and Polish at 320, 390 and 1440 pixels, including a deliberately delayed voice script, mode switching, microphone cleanup, overflow and axe WCAG A/AA. The reviewer completed a fictional booking in each language after switching modes and confirmed the reference survived another switch. A deliberate resume-guard bypass failed the four language and entry-mode regression cases. See [PR #86 and release checks](https://github.com/michalfrackowiak/hotel-ai/pull/86/checks).

Production deployed revision `1528de1` on 23 November 2026 with the matching Nginx guest snippet. Public HTTPS checks from outside the server passed both languages on both new routes, the combined reception, health, admin login and static scripts. The SQLite backup passed its checksum, integrity and foreign-key checks. The disposable restore passed bilingual chat, a fictional booking and idempotent replay, and the previous image read the restored database. Live English and Polish Piper synthesis and Vosk microphone-format and silence checks passed. The routed workers kept their original container IDs and start times. The independent reviewer approved the rollout and rollback ordering.

The [speaking animation](#voice-speaking-animation) followed this release.

## Admin workflows

The admin homepage groups shortcuts for reception, reservations and speech. Each shortcut uses Django's model permissions. Staff can filter confirmed reservations by stay timing, pause new reservations for an individual room, and inspect saved date parser settings with a fictional English or Polish reply.

Existing rooms default to accepting reservations. The booking transaction rechecks the switch for every new confirmation, including outstanding quotes. Existing reservations and same-key retries still resolve. An older release can read and create room rows after the migration, but it will ignore any room pauses until the new release is restored. Check paused rooms before a rollback.

Independent review approved the revised admin screens. Chromium found no horizontal overflow or axe WCAG A/AA violations at 320, 390 and 1440 pixels. Eleven new Django regressions passed. The local suite reported one existing Windows recovery-client deadline error out of 259 tests; that error reproduced in an unchanged baseline checkout.

Production release on 23 November 2026 deployed PR #85 (b9b0467), including the guest styling from PR #84. The checksum-verified native ARM64 image passed the system check, migration drift check and all 11 focused admin tests in a network-isolated container. The cutover verified the SQLite backup checksum, integrity and foreign keys. The disposable restore passed bilingual chat, fictional booking, idempotent replay and the previous image's read check after migration. The live web service is healthy, all migrations are applied, and existing rooms accept reservations. The original speech workers kept running. English and Polish Piper synthesis and Vosk microphone-format smoke checks passed, and public HTTPS returned 200 for health, both reception pages and admin login. Private evidence is retained under the root-only operator directory scenario-release.gArFa05d.

Next action: continue the physical microphone, sustained mixed-load and replacement-host acceptance checks.

## Guest frontend styling

The first 0.7 visual update applies Neptun Resort branding, a shared navy and warm-neutral palette, and compact mobile layouts to reception, availability, reservation and booking lookup. Browser booking and voice controls retain their existing behavior.

Verification includes 248 passing Django tests, a clean migration drift check, and independent Chromium review across six widths from 320 to 1440 pixels in both languages. The reviewer identified excess mobile header and intro height. The revised layout kept navigation to one row and improved the composer position at 390 and 760 pixels. The reviewer approved the revised styles with no open findings.

Next visual step: add approved hotel photography and extend the styles to account views when those views are available. Continue the hardware acceptance checks below independently.

## Latest milestone

Persistent systemd startup is installed and has passed a real reboot on the ARM64 production host. Boot ID changed from `51b89ac7-9c11-4a1e-9fc5-60babf1541cf` to `bdab942b-23d1-403c-a100-420ec65b9aef`; the controller passed authenticated readiness before web started. A fresh booking backup and both candidate/rollback image checks passed. Post-boot English and Polish Piper/Vosk, local health, public health, reception and admin login checks passed. Public HTTPS admin login is authentication-protected and rate-limited; HTTP redirects to HTTPS. The web container uses the pinned image, original booking volume and traffic mount with Docker restart disabled. Only the routed primary workers are running; standby and legacy fixed workers remain stopped. Provider switching and recovery actions remain disabled. [Installation and production reboot evidence](speech-pilot-systemd.md#production-reboot-check)

The operational cutover first encountered an unsupported Docker Compose `create --no-deps` option and automatically restored the fixed stack. The fixed stack passed bilingual Piper/Vosk smoke checks before the corrected staffed cutover proceeded. The persistent stack later completed a real reboot; Django briefly returned 502 during startup, then recovered after controller readiness and migrations. The current backup is retained under the server's root-only operator path recorded in the reboot evidence.

The next implementation milestone is version 0.6 scenario editing. The [booking scenario flow inventory](scenario-flow-inventory.md) maps the current English and Polish booking paths, channel behavior and older draft handling. The [version records](scenario-version-records.md) define separate language and channel scopes, pinned shared defaults and the draft graph. The Django admin supports structured wording and timed voice segments for mapped draft steps. Validation checks the structure, consent path and outcome coverage of bilingual web drafts. The internal publisher materializes pinned shared defaults and atomically validates, seals, selects, and audits versions. Rollback revalidates the retained graph before selecting it. Staff review shows the effective graph diff and recent audit history. Confirmation checks a short-lived signed review, the latest audit revision, and the reviewed graph fingerprint. New web drafts persist their selected version and entry channel. Browser chat and indexed speech playback read supported wording from the pinned version. Booking progression still uses the existing engine. Independent source review and hosted Django and Docker Compose checks passed before [PR #82](https://github.com/michalfrackowiak/hotel-ai/pull/82) merged. On 22 November 2026, commit `0399481ff0ec72e3cfb6fc80b435d1ff200973db` deployed on ARM64 as image `sha256:6832d5e366f86883f523866c10a044760d6c7afa7bb536e558e130b793d74148`. The native build used a checksum-verified source archive and a temporary CPU- and memory-limited builder. The fresh private SQLite backup passed its checksum, integrity and foreign-key checks. A disposable restore passed the new migrations, bilingual chat start, fictional booking and idempotent replay checks, and the previous image read the migrated copy. Production systemd services and container health passed. Both existing speech workers passed live English and Polish Piper and Vosk checks, and public health, reception and admin login returned HTTP 200. The backup and previous web approval are retained in the root-only server directory `/var/lib/hotel-ai-speech/operator/scenario-release.6fNILQZ9`. Earlier acceptance checks remain open as listed under [Next action](#next-action).

The opt-in worker boot gate rechecks the original route and journal identities, durable agreement, open admission without claims, worker approvals and capacity before opening the controller listener. The checksum-verified ARM64 fixture confirmed refusal on an interrupted operation with unchanged workers and stores, then restored revision 4, selected workers, bilingual drafts and audit history. All 206 production health samples passed and production identities matched. Independent review verified retained-claim and journal-replacement regressions. Next action is implementing the persistent systemd controller and web ordering and proving it with an actual reboot of a disposable host. [Boot gate, verification and service design](speech-pilot-boot-gate.md)

The disposable restart rehearsal stopped all four staged workers after revision 4, reopened the original route store and journal, and restarted only the selected pair. The second Django process recovered both original drafts and verified speech and audit history. The capped ARM64 run took 151 seconds, passed all 201 production health samples, and left the production controller and seven container identities unchanged. Independent review checked refusal on pending recovery and production CPU cap drift. Next action is a persistent startup design with a fail-closed boot gate and a disposable full reboot check. [Restart procedure and results](speech-pilot-restart.md)

The ARM64 routed speech pilot went live in a staffed window with the pinned candidate and a verified private booking backup. The candidate and rollback images passed against disposable restores. Bound English and Polish STT/TTS, revision-zero controller status, SSH-forwarded admin availability and public guest traffic passed. The fixed and standby workers remain stopped and staff actions are disabled. Two attempts returned to the fixed stack before live migrations. The successful run added Nginx response polling and writable tmpfs for the rollback compatibility check. Independent review approved the activation and verified the backup helper on fictional ARM64 fixture data. The controller is transient. Next action is a staged reboot recovery drill before considering staff provider actions. [Live cutover evidence](speech-pilot-live.md) · [PR #75 and checks](https://github.com/michalfrackowiak/hotel-ai/pull/75/checks)

The production candidate and rollback Django images are cached and pinned on ARM64. The candidate passed an isolated Gunicorn and migration smoke test with English and Polish reception and admin routes. Both actual Compose configurations passed quiet validation. The verified overlay and full IDs are in the root-only operator directory. Independent review passed all five Compose checks and verified regressions for builds, pulls, and fallback tags. The fixed production stack and four stopped routed workers matched their baseline. Next action is confirming the staffed cutover window, taking and verifying the fresh booking backup while writes are paused, and activating with the pinned images. [Pinned image verification](speech-pilot-web-images.md)

Production pilot preparation (`develop/speech-pilot-provisioning`) provisioned the locked UID/GID 10001 controller account, four stopped workers using cached ARM64 images, root-only rollback inventory and credential, and both private revision-zero stores. The initial archive permissions and unsupported account option were corrected before the independently reviewed identity-only resume. All six health samples passed. The production container and booking volume identities matched the baseline. SQLite and native runtime checks passed and public HTTPS returned 200 for reception and 404 for admin. Local tests verified that preparation refuses a web dependency, any non-stopped Compose command, and partial state containing an existing configuration. Next action is pinning a candidate Django image and the known-good rollback image, then taking a backup and activating during a staffed window. [Preparation and verification](speech-pilot-provisioning.md) · [PR #73 and hosted checks](https://github.com/michalfrackowiak/hotel-ai/pull/73/checks)

Offline pilot initialization (`develop/speech-pilot-initialization`) validates the approved stopped workers on their internal bridge, reserves fresh private SQLite paths, and creates the revision-zero routes with the journal bound to the traffic-store inode. The implementation owner added the initializer and focused tests. The hosted fixture and native ARM64 rehearsal use the same command before starting the primary pair. The checksum-verified ARM64 run passed in 85 seconds with 116 successful production health samples, all four staged route switches, both booking drafts preserved, and verified cleanup. The host preflight found UID/GID 10001 available and port 8093 free. Next action is provisioning the production account and stopped workers with actual approvals, preparing the private stores and confirming the staffed live cutover and rollback window. [Initialization procedure and evidence](speech-pilot-initialization.md)

Independent Linux review passed six initializer, 13 endpoint and 11 existing runtime tests. Removing journal exclusivity, allowing worker port publication, or permitting the Docker socket in the Django traffic tree each failed a regression test. [PR #72 and hosted checks](https://github.com/michalfrackowiak/hotel-ai/pull/72/checks)

Production routed speech configuration (`develop/speech-cutover-config`) adds an opt-in Compose overlay with loopback Gunicorn, the existing booking volume, a separate traffic bind mount and four explicitly profiled private workers. Staff switch and recovery actions are disabled. The implementation owner added three config checks and integrated them with hosted CI. The checks passed on Windows and in a checksum-verified temporary copy on native ARM64. Server web health passed and the fixture was removed. The next action is preparing the private controller account and stores, generating approvals from the actual stopped workers, and arranging the staffed cutover and rollback window. [Cutover configuration and checks](speech-cutover-config.md)

Independent review approved after verifying that mutations for port publication, a non-internal bridge, enabled staff switching and automatic traffic-directory creation each fail the fixture. The four runtime tests passed locally. One Windows controller test timed out in the SQLite drain process suite and passed on immediate focused rerun. [PR #71 and hosted checks](https://github.com/michalfrackowiak/hotel-ai/pull/71/checks)

Private admin cutover rehearsal (`develop/speech-private-cutover-check`) passed on the ARM64 server with the production web UID and a disposable loopback port. The SSH-forwarded Django login passed with CSRF. Direct TCP from the workstation failed, public `/admin/` returned 404, production container state matched, and cleanup was verified. Independent review approved the fixture and the archive and stdin newline fixes. The 1.45-CPU overlap budget includes Django and matches the earlier short ARM64 drill. Production activation still needs final worker approvals, shared-directory ownership and a cutover window. [Rehearsal evidence](speech-private-cutover-check.md)

Speech rollout rehearsal (`develop/speech-rollout-rehearsal`) defines the loopback staff and controller topology and exercises the fixed-endpoint fallback with an isolated booking database backup. The fixture owner implements the rehearsal. The parent records the rollout procedure and verifies it with an independent reviewer. [Production rollout guide](speech-production-rollout.md)

The focused SQLite backup test passed. Independent review approved the fixture and reproduced a failure after removing exclusive snapshot creation. The server read-only check found a healthy loopback web listener and confirmed the existing one-CPU caps on both speech workers. Hosted CI runs the full restore and fixed speech fallback on fictional state. The next cutover gate is an isolated check of the final Gunicorn listener, private staff access, and approved production worker limits.

ARM64 runtime staging (`develop/arm64-speech-runtime-staging`) reuses the full runtime drill on the native hotel server with capped disposable workers and production health monitoring. The implementation agent owns server-mode isolation and the parent owns controlled execution and release verification, with independent review. [Server staging method](speech-runtime-arm64-staging.md)

The hash-verified ARM64 run passed in 84 seconds. It recovered the staged pending request at revision 0, switched all four slots through revision 4, preserved both booking drafts across real bilingual speech requests and removed its fixture. All 115 production loopback health samples passed with p95 4.28 ms and maximum 42.25 ms. Production container/image identity, start times and health matched before and after. Two local safety tests passed, and independent review verified that bypassing preflight fails the guard test. Next action is the production rollout plan, including private admin connectivity, approved worker topology, backup and rollback rehearsal. Production switching remains disabled.

Speech runtime staging (`develop/speech-runtime-staging`) joins the native Linux controller, pinned Piper/Vosk workers, and Django admin and guest flows in a disposable CI stack. Separate owners implement the fixture and the Django drill. The parent integrates the workflow and records verification with independent review. [Staging scope and limits](speech-runtime-staging.md)

The local controller suite passed with 148 collected and two Linux-only checks skipped on Windows. All 18 focused readiness tests passed after independent review reproduced the cold-listener regression by disabling connection retries. The staging scripts compile and refuse execution outside hosted Linux CI. The hosted workflow runs the actual disposable drill, including recovery, cold worker starts, all four switches, guest speech and cleanup. Next action is ARM64 staging against a private server fixture, including capacity and the intended admin connection.

Admin provider switching (`develop/admin-speech-switch`) applies one EN/PL STT/TTS planned assignment through the private control API. The implementation agent owns admin views, audit records and forms. The parent owns bounded transport, documentation and release verification, with independent review. [Switching workflow and configuration](admin-speech-switch.md)

All 240 Django tests passed, including 16 new switch tests. System, migration drift and whitespace checks passed. Independent review approved after a deliberate in-memory change confirmed that the overlap regression catches a discarded controller result. The clean switch and recovery suites passed all 34 focused tests. Requests use signed plan previews, a recorded attempt before dispatch and the same ID on retry. Unsent requests can be cancelled while retaining their audit records. CI verifies the controller, Docker and bilingual speech stack. The feature defaults to disabled. Next milestone is full runtime staging with real workers and private admin connectivity.

Admin recovery (`develop/admin-speech-recovery`): [review, save and confirm workflow](admin-speech-recovery.md). The implementation agent owns the audit model/migration, admin flow and tests; the parent owns bounded recovery transport, response validation, documentation and release verification, with independent review. Requests are saved before dispatch, retain the same payload across retries and pin the configured controller URL.

All 224 Django tests passed, including 11 recovery admin and seven transport tests. System, migration drift and whitespace checks passed. Independent review approved the authorization, CSRF, save-before-dispatch, response correlation and retry behavior. In-memory permission bypass failed the authorization regression as expected. Review also identified duplicate preview submissions after completion, now redirected to the original record. UTF-8 transport preserves the full 500-character reason limit. CI runs the controller, Docker and bilingual speech regressions. Provider switching with durable requests and full runtime staging are next. Stale or rejected records can require offline operator review. The feature defaults to disabled and awaits staging.

Admin controller status (`develop/admin-speech-status`): [live status view and configuration](admin-speech-status.md). The implementation agent owns bounded status transport, validation, admin view and tests; the parent owns documentation and release verification, with independent review. Four route comparisons, revisions and pending operation IDs expose current controller state without changing it.

Verification: all 206 Django tests (10 live-status tests) passed; the 147-test controller suite passed with two Linux-only checks skipped locally. System, migration drift, compile and whitespace checks are clean. Independent review approved the client, permission checks, rendering and documented boundaries. An in-memory permission bypass failed the authorization regression, followed by a clean focused rerun. Real HTTP tests cover the authenticated GET path, redirects/errors, malformed and oversized data, elapsed response deadline, disabled configuration, proxy isolation and credentials on stdin; admin tests verify four-slot rendering, pending/mismatch feedback, staff permissions, GET-only handling and no plan writes. Next action: staff-authorized switch/recovery actions with durable request IDs, then complete runtime staging. No production deployment or controller activation is included.

Controller startup (`develop/speech-controller-startup`): [private manifest and runtime](speech-controller-startup.md). The implementation agent owns configuration, runtime composition and tests; the parent owns recovery capacity verification, documentation and release checks, with independent review. Existing stores are required, one runtime owns a route store, and recovery rechecks real configured capacity.

Verification: the 147-test controller suite passed locally with two Linux-only privacy/socket tests skipped, and all 196 Django tests passed; system, migration drift, compile and whitespace checks are clean. Independent review approved runtime ownership, state preservation, shutdown waiting and the concrete recovery verifier. In-memory owner-lock and recovery-capacity bypasses both failed their regressions; clean focused reruns passed. An existing successful-drain test hit its 200 ms disk deadline; its isolated suite passed, and review approved using the production five-second budget for that success test while preserving the separate short-deadline regression. The full controller rerun passed. CI runs the Linux-specific checks plus existing real Docker and bilingual speech fixtures; end-to-end startup with real configured model workers still needs staging. Next action: private admin status/switch/recovery integration, then controlled staging of the complete configured runtime. No production deployment or service activation is included.

Speech endpoint binding (`develop/speech-endpoint-binding`): [identity checks and topology](speech-endpoint-binding.md). The implementation agent owns Docker endpoint verification, bound readiness, backend consistency and tests; the parent owns the isolated Docker network fixture, docs and release verification, with independent review.

Verification: all 135 controller tests (11 endpoint tests) and 196 Django tests passed; system, migration drift, compile and whitespace checks are clean. An initial Windows cross-process traffic drain test failed, then its isolated 8-test suite and full 135-test rerun passed without traffic code changes. Independent review fixed a test cleanup lifetime issue, approved the final diff and safe Docker fixture, and verified that bypassing the post-probe identity check fails the drift regression, followed by a clean focused rerun. Linux CI revealed that the same fixture's global filesystem mock also affected route-store opening; narrowing it to Docker socket validation fixed the fixture, with 11 focused tests passing. CI verifies a real approved private bridge endpoint and rejects wrong network/address and stopped workers. Bound readiness is opt-in and combines two ten-second Docker verification budgets with the eight-second probe budget. Next action: validated local startup composition for the native Linux bridge topology, then private admin switching/recovery. No production deployment or route changes are enabled.

Private operation dispatch (`develop/private-speech-dispatch`): [HTTP protocol and boundaries](private-speech-dispatch.md). The implementation agent owns the separate control listener, strict parsing and HTTP tests; the parent owns Docker fixture composition and docs/release verification, with independent review. Status exposes journal and observed routes, switches retain durable idempotency, and recovery audits use a configured service actor.

Verification: all 124 controller tests (11 HTTP dispatch tests) and 196 Django tests passed; system, migration drift, compile and whitespace checks are clean. Independent review approved the final diff and safe Docker fixture. Bypassing token comparison in memory failed the authentication regression; a clean 11-test rerun passed. Real HTTP tests cover strict framing/schema, actor spoof rejection, durable replay, observed recovery state, concurrent admission, body deadlines, worker bounds and error redaction. CI composes authenticated HTTP switching and recovery with disposable approved Docker workers; readiness and external verification remain fictional. Next action: validated production composition and endpoint/container binding, then private admin switch/recovery integration. The inventory command stays read-only; no production deployment or public mutation route is enabled.

Audited routed recovery (`develop/routed-switch-recovery`): [recovery verification and ordering](routed-switch-recovery.md). The implementation agent owns recovery coordination, all-slot gate primitives and fault tests; the parent owns CI fixture composition and docs/release verification, with independent review. Recovery adopts exact verified routes, retains uncertain claims, records an audit checkpoint before resuming, and rechecks pending retries.

Verification: all 113 controller tests (14 recovery tests) and 196 Django tests passed; system, migration drift and whitespace checks are clean. Independent review approved the final diff and verified that bypassing worker reconciliation in memory fails its regression, followed by a clean focused rerun. Real SQLite fault tests cover publication gaps, audit/final-write failures, interrupted resume, restart/retry, retained claims and unchanged completed history. The reviewed CI fixture exercises publication-gap recovery with disposable Docker workers; readiness and its external verifier remain fictional. Next action: authenticated private switch/recovery dispatch and admin integration, with verified deployment policy and endpoint binding. No production deployment is enabled.

Durable routed switches (`develop/durable-routed-switches`): [ordering and recovery boundaries](durable-routed-switches.md). The implementation agent owns the coordinator, journal interfaces and fault tests; the parent owns isolated CI composition and docs/release verification, with independent review. Routed publication stays closed until selected state is durably checkpointed; uncertain publication/checkpoint outcomes remain pending instead of being blindly retried.

Verification: all 99 controller tests (13 routed-executor tests) and 196 Django tests passed; system, migration drift and whitespace checks are clean. Independent review approved and verified that skipping the durable checkpoint in memory breaks the ordering regression, followed by a clean 13-test rerun. Real SQLite fault tests cover uncertain publication, checkpoint/final-write failures, crash/restart, cleanup failure, catalog/store binding and replay without effects. The reviewed CI fixture composes the coordinator, real routed claims, approved Docker controls and fresh resource admission; readiness and traffic payloads remain fictional. Next action: coordinated audited recovery across route/traffic/journal/container state, then authenticated dispatch and admin switching. No deployment or public mutation endpoint is enabled.

Atomic speech route publication (`develop/speech-route-publication`): [store and lifecycle boundary](speech-route-publication.md). The implementation agent owns routed-store validation/publication and controller tests; the parent owns web dispatch, tests, docs and CI, with independent review. Version-2 stores bind immutable approved endpoints to atomic route/claim selection and reject drift. Publication changes one closed, empty slot with an exact revision check and keeps it closed.

Verification: all 86 controller tests (seven routing tests) and 196 Django tests (five web routing tests) passed; system, migration drift and whitespace checks are clean. Independent review approved storage, web dispatch, cache behavior, docs and CI. Removing the closed-slot publication guard in memory caused its regression to fail; a fresh reviewer completed the clean seven-test rerun. Coverage includes cross-process route visibility, failed SQLite update rollback, uncertain claims, configuration drift, no fallback and welcome regeneration. CI initializes a routed store and exercises real bilingual Piper/Vosk web traffic. Next action: coordinate durable journal commit, route publication and resumption with crash recovery, then authenticated dispatch/admin integration. The current lifecycle sequence is intentionally not wired to publication. Not deployed.

Shared speech traffic draining (`develop/speech-traffic-draining`): [gate and recovery limits](speech-traffic-draining.md). The implementation agent owns the SQLite gate/process tests; the parent owns web integration, web tests, documentation and CI, with independent review. The optional shared store admits fixed EN/PL STT/TTS claims, closes admission before bounded draining, and retains uncertain or crashed claims across restarts. Current fixed endpoints and default behavior remain.

Verification: all 79 controller tests (eight traffic tests) and 191 Django tests (seven web traffic tests) passed; system, migration drift and whitespace checks are clean. Independent review approved after fixing retention for oversized/truncated responses and removing writer contention from the subprocess test. Removing uncertain-claim retention in memory caused its regression to fail; clean tests passed afterward. CI initializes a disposable store and enables the gate for real bilingual speech smoke checks. Uncertain/crashed claims do not expire, and offline quiescence is required before repair. Next action: atomic route publication, authenticated switch dispatch and reconciliation spanning route state and retained traffic claims. No production deployment or live provider switching is enabled.

Controller resource admission (`develop/controller-resource-admission`): [gate and limits](speech-controller-admission.md). The implementation agent owns policy, fresh-resource checks, lifecycle integration and CI fixture coverage; the parent owns documentation/release verification, with independent review. Conservative overlap accounts for current/proposed routes and every approved running worker, with a second check after draining before replacement startup.

Verification: all 71 controller tests (eight resource-admission tests) and 184 Django tests passed; system, migration drift and whitespace checks are clean. Independent review approved and reran 21 admission/backend/lifecycle tests. Removing the observed CPU guard in memory caused the capacity regression to fail; the restored suite passed. Coverage includes shared/image accounting, no stop credit, invalid/stale observations, same-controls binding, and resource loss during draining with no container mutation. CI runs deterministic denial and switching/replay/rollback against real constrained Docker fixtures and fresh host observations. Fixture traffic/model checks and artifact sizes are synthetic; host placement remains an operator assertion, not automatic attestation or capacity reservation. Next action: guest admission/draining and atomic routing/dispatch integration, with explicit deployment topology and endpoint binding. Not deployed; physical microphone and full-host recovery gates remain open.

Speech readiness deadline (`develop/speech-readiness-deadline`): [deadline boundary](speech-readiness-probes.md#total-probe-deadline). The implementation agent owns the worker boundary and regression tests; the parent owns documentation/release verification, with an independent reviewer. An elapsed budget now covers the complete approved inference probe, and timed-out workers are terminated and reaped. No guest route or provider selection is changed.

Verification: all 63 controller tests (17 readiness tests) and 184 Django tests passed; system, migration drift and whitespace checks are clean. Real HTTP fixtures verify trickling headers/body time out, workers exit and are reaped, and a subsequent healthy probe succeeds. Independent review approved the final diff and verified that removing the late-success deadline guard in memory causes its regression to fail, followed by a clean 17-test rerun. CI exercises all four real Piper/Vosk probes through this worker boundary. OS process creation/reaping can add scheduling overhead, and cancelling a local probe does not cancel server inference. Next action: authoritative admission, guest admission/draining and atomic routing/dispatch integration. Endpoint-to-container binding, physical microphone and full-host recovery gates remain open. Not deployed.

Speech readiness probes (`develop/speech-readiness-probes`): [inference checks and limits](speech-readiness-probes.md). The implementation agent owns immutable probe configuration, callbacks/tests and smoke CLI; the parent owns docs/CI/release verification, with independent review. Piper performs fixed bilingual synthesis and Vosk processes fictional silence; bounded responses and strict format checks supply actual language-specific readiness instead of container state alone. No guest audio is collected.

Verification: all 59 controller tests (13 readiness/CLI tests) and 184 Django tests passed; system, migration drift and whitespace checks are clean. Independent review found and verified a fix for malformed WAV chunk errors, then approved the final diff. Removing the response-size guard in memory made the oversized-response regression fail. CI additionally runs all four probes against real Piper/Vosk services on private Docker networks. Next action: authoritative admission, guest admission/draining and atomic routing/dispatch integration, including an absolute readiness deadline. Probe success is not semantic accuracy, endpoint identity attestation or capacity evidence. Not deployed; physical microphone/full-host recovery gates remain open.

Docker lifecycle composition (`develop/speech-docker-lifecycle`): [integration boundary](speech-docker-lifecycle.md). The implementation agent owns backend composition, tests and isolated lifecycle smoke; the parent owns docs/CI/release verification, with independent review before fixture execution. Required injected admission, traffic, readiness and recovery interfaces connect durable execution to approved Docker controls. No permissive production defaults or guest-facing mutation endpoints are added.

Verification: all 46 controller tests (including five backend-composition tests) and 184 Django tests passed; system, migration drift and whitespace checks are clean. A fresh independent reviewer approved backend and isolated CI fixtures before execution and confirmed that bypassing language readiness causes the rollback regression to fail. CI will verify real shared-worker switching, durable replay and readiness-failure rollback with three constrained sleeping-process fixtures and finally cleanup. Next action: actual bounded speech-model probes, authoritative resource admission, guest draining and atomic routing with authenticated dispatch. CI fixture gates/models are fictional and do not validate guest behavior or speech readiness. Not deployed; physical microphone/full-host recovery gates remain open.

Approved Docker controls (`develop/speech-docker-control`): [mutation boundary](speech-docker-control.md). The implementation agent owns start/stop adapter/tests, the parent owns docs/CI verification and release, with independent review before real fixture execution. The adapter requires explicit pinned Linux daemon access and immutable container ID/image/limits/ownership approvals, checks before and after acting, and exposes no create/pull/remove/exec operations. It remains disconnected from lifecycle/HTTP/admin/guest routes.

Verification: 41 controller tests (including six control-adapter tests) and all 184 Django tests passed; system, migration drift and whitespace checks are clean. Independent review approved the adapter and isolated CI fixture before execution and confirmed that omitting ownership validation causes mismatch regressions to fail. CI will verify real start/stop and idempotent calls using an ephemeral no-network, read-only, capability-dropped container limited to 32 MiB and 0.25 CPU, removed in a finally block. No local Linux socket is available on this Windows workstation, so real adapter execution is delegated to CI. Next action: compose controls with authoritative admission, bounded model-readiness probes, guest draining/routing and durable reconciliation. Post-command uncertainty must not be retried blindly. Not deployed; physical microphone/full-host recovery gates remain open.

Explicit journal reconciliation (`develop/speech-journal-reconciliation`): [recovery contract](speech-journal-reconciliation.md). The implementation agent owns journal locking/reconciliation/tests, the parent owns docs/release checks, with independent review. Execution and reconciliation share an OS file lock; a verifier must approve proposed routes before an audited atomic recovery clears pending/blocked work. Recovery IDs are idempotent, expected revisions prevent stale repair, and completed history remains intact. No production verifier or mutation endpoint is connected.

Verification: all 35 controller tests (seven reconciliation tests) and 184 Django tests passed; system, migration drift and whitespace checks are clean. Tests include a real subprocess lock, failed SQLite audit-write rollback, concurrent execute/reconcile exclusion, preserved completed outcomes and bounded history. Independent review approved and verified that bypassing a negative verifier result causes the denial regression to fail. Next action: pinned allowlisted Docker backend and authoritative reconciliation verifier, then guest draining/readiness/routing integration. Caller-supplied audit actors are not authentication. Not deployed; physical microphone/full-host recovery gates remain open.

Durable lifecycle journal (`develop/speech-durable-journal`): [restart and recovery behavior](speech-durable-journal.md). The implementation agent owns the SQLite wrapper/tests, the parent owns docs/release verification, and an independent agent reviews. Pending work is persisted before backend calls; completed outcomes and route state are saved together. Interrupted operations block further execution instead of being silently replayed. The journal is separate from guest data and no production mutation endpoint is enabled.

Verification: 28 controller tests (including seven durable-journal tests) and all 184 Django tests passed; system, migration drift and whitespace checks are clean. Restart replay, interrupted starts, two-instance exclusion, catalog drift, persisted recovery blocks and malformed stores are covered. A SQLite trigger forces failure during final outcome storage and verifies atomic rollback leaves the pending record intact. Metadata identity and rollback-error handling were hardened during review. A fresh independent reviewer approved, reran seven journal tests, and confirmed that removing the pending-operation gate causes the concurrent-instance regression to fail. Next action: explicit audited reconciliation and a pinned allowlisted Docker backend, then bounded guest draining/readiness and authoritative routing. Durable uncertain-work detection is not automatic recovery. Not deployed; physical microphone/full-host recovery gates remain open.

Lifecycle executor core (`develop/speech-lifecycle-executor`): [sequence and integration requirements](speech-lifecycle-executor.md). The implementation owner is the lifecycle agent; the parent owns docs/release verification, with an independent reviewer. The core serializes revision-checked idempotent switches through an injected backend, retaining shared deployments and requiring readiness before route commit. It is not connected to Docker, HTTP mutation endpoints or guest routes; backend failure tests verify rollback and recovery outcomes.

Verification: 21 controller tests (including eight lifecycle tests) and all 184 Django tests passed; system, migration drift and whitespace checks are clean. A fresh independent reviewer approved after the original agent reached its usage limit, and confirmed that stopping the old worker unconditionally causes the shared-ownership regression to fail. Tests cover revision/idempotency conflicts, bounded journal exhaustion, concurrent admission, readiness failures, partial starts, cleanup failures and recovery latching. Next action: durable operation journal/reconciliation and a pinned allowlisted Docker backend, then bounded guest draining/model readiness and routing integration. Process-local locking/journaling is not restart-safe execution. Not deployed; physical microphone/full-host recovery gates remain open.

Resource admission preview (`develop/speech-resource-admission`): [policy and accounting](speech-resource-admission.md). The implementation agent owns evaluator/admin integration/tests, the parent owns Compose/docs/release checks, and another agent reviews. The transition page evaluates a separate local policy against the same snapshot: pinned daemon, manually confirmed native-host topology, full overlap memory plus reserve, CPU count, and distinct-image peak artifact estimates plus disk reserve. Missing policy/measurements block the preview; no cache or active-worker growth credit is taken.

Verification: all 184 Django tests passed; system, migration drift, Compose configuration and whitespace checks are clean. Nine focused admission/transition tests cover exact boundaries, shared-image counting, full active-worker growth reservation, missing policy/observations, pin/topology rejection and malformed configuration. Independent review approved, reran the nine focused tests, and confirmed that removing the memory-capacity comparison causes the active-worker growth regression to fail. This is a point-in-time preview, not execution authorization or automatic topology verification. Next action: serialized lifecycle execution with immutable approved inputs, controller-side revalidation, draining, shared ownership, readiness and rollback. Not deployed; physical microphone/full-host recovery gates remain open.

Docker daemon identity (`develop/speech-daemon-identity`): [configuration and limits](speech-daemon-identity.md). The implementation agent owns controller/client/template/tests, the parent owns docs and release verification, with a separate reviewer. Inventory identifies its daemon and supports paired explicit local Unix-socket and expected-daemon-ID configuration. Legacy context-based observation remains labeled unverified. Pinning prevents silent context changes but does not prove physical co-location through proxy sockets or Desktop VMs.

Verification: 13 controller tests and all 180 Django tests passed; system, migration drift and whitespace checks are clean. A stopped isolated Docker fixture verified actual daemon identity and container projection through the legacy context, correctly labeled unverified; the fixture was removed. CI now checks that identity projection too. A fresh independent reviewer approved the diff, reran 13 controller and nine client/admin tests, and confirmed that removing the daemon-ID comparison causes the mismatch regression to fail. No resource admission or lifecycle actions are enabled. Next action is verified host topology, explicit memory/disk reserves and artifact requirements, followed by serialized execution, draining, readiness and rollback. Not deployed; physical microphone/full-host recovery gates remain open.

Controller host resources (`develop/speech-host-resources`): [measurement scope](speech-host-resources.md). The implementation agent owns controller observations, client validation, template and tests; the parent owns docs/release checks, with independent review. Linux controller-host CPU, available physical memory and explicitly configured filesystem space augment inventory. Missing/unsupported metrics remain unknown; no filesystem path is returned. Legacy controller responses remain readable. Measurements describe the controller host, not a remote Docker daemon or Desktop VM.

Verification: nine controller tests and all 178 Django tests passed; system, migration drift and whitespace checks are clean. A disposable, network-isolated Linux container with a read-only root filesystem passed real `/proc/meminfo` and explicit-filesystem checks and was automatically removed. This probe verifies collection inside Docker Desktop's Linux environment, not production capacity. A fresh independent reviewer approved the diff, reran nine controller and seven client/admin tests, and confirmed that allowing available memory above total makes the regression test fail. No admission policy or activation is introduced. Next action: bind observations to verified daemon/host identity and explicit memory/disk reserves and artifact requirements before serialized lifecycle execution, draining, readiness and rollback. Not deployed; physical microphone/full-host recovery gates remain open.

Transition budget preview (`develop/speech-transition-budget`): [accounting and limitations](speech-transition-budget.md). The implementation agent owns the service/admin/tests, the parent owns docs and release verification, and an independent agent reviews the diff. The preview combines static-plan validation with fresh controller inventory and retains all observed active workers while counting distinct planned workers once. Unknown limits, conflicting names and uncovered hosts block the report. No stop credit, live route inference or execution is introduced.

Verification: all 176 Django tests passed, with system/migration and whitespace checks clean. Five focused tests cover exact budgets, retained unplanned/shared workers, active/inactive states, conflicts, unknown limits, uncovered hosts, malformed catalog blockers, permission checks and unchanged records. Catalog values are captured in a database transaction before HTTP; edits during retrieval do not mix planning inputs. Independent review approved and verified that omitting paused/restarting/removing workers makes the overlap regression fail. Next action: observed physical resource/disk admission and serialized lifecycle execution with immutable approved inputs, draining, shared ownership, readiness and rollback. This configured-budget preview is not measured headroom or an activation permit. Not deployed; remaining microphone and full-host recovery gates stay open.

Admin observed inventory (`develop/speech-admin-inventory`): [configuration and interpretation](speech-admin-inventory.md). The implementation agent owns the controller client, admin page and tests; the parent owns Compose/docs/release checks, with independent subagent review. Explicit private configuration enables authenticated inventory retrieval. The client rejects redirects, environment proxies, wrong hosts and stale/malformed responses; staff see exact host/container comparisons with planned image references and configured resource limits. Snapshots do not mutate planning records or activate containers. Default configuration is disabled.

Verification: all 171 Django tests passed, with system/migration/Compose configuration and whitespace checks clean. Five focused tests cover real HTTP bearer authentication, redirect/proxy rejection, size/schema/freshness validation, malformed HTTP/JSON, restricted admin access, escaped labels and unchanged planning data. Independent review approved and confirmed the stale-response test fails when freshness validation is weakened in an isolated process. No production controller route or service is installed; not deployed. Next action remains observed transition admission and serialized lifecycle execution: resource/disk headroom, immutable approved inputs, draining, shared ownership, readiness and rollback. CPU limits and Docker health are not measured capacity or model readiness; full-host recovery and physical microphone gates remain open.

Private controller inventory (`develop/speech-controller-inventory`): [operator guide](speech-controller.md). The implementation owner is the controller agent, with the parent owning CI/docs and release verification and a separate agent reviewing the boundary. The standalone loopback-only HTTP service authenticates every inventory request, inspects only locally allowlisted containers through fixed Docker arguments, and returns selected state/image/resource-limit fields. It has bounded workers, socket/Docker deadlines and single-call admission. No Django connection, Docker mutation, route activation or production service installation is included.

Verification: five controller tests and all 166 Django tests passed. Independent review checked authentication, fixed Docker arguments, response projection/validation, bounded calls and redacted failures; an isolated authentication mutation caused the HTTP regression test to fail. A real stopped Docker fixture exposed an absent-healthcheck template error; after fixing the lookup, observation correctly reported created/no healthcheck, 0.25 CPU and 32 MiB. The isolated fixture had no network or mounts, was never started and was removed. CI now runs both controller tests and this real-Docker projection check. Not deployed. Next action: connect observed inventory to admission and serialized switching, including measured resource/disk checks, immutable approved execution configuration, draining, shared ownership, readiness and rollback. Inventory limits are configured limits, not measured headroom; health status alone does not prove model readiness. Static preflight remains separate, and full-host recovery/microphone gates remain open.

Static speech-plan preflight (`develop/speech-plan-preflight`): [configuration and limits](speech-plan-preflight.md). The implementation agent owns the read-only service/admin/tests, the parent owns Compose/configuration documentation and release verification, and a separate agent reviews the diff. The private admin checks all four assignments against locally configured host architecture, pinned-image allowlists and reserved CPU/RAM budgets. Shared deployments count once, distinct instances count separately, and incomplete checksum/license metadata blocks the report. Default configuration approves no hosts. Invalid policy blocks only the preflight, not application startup. No schema or live speech changes.

Verification: all 166 Django tests passed, including 12 focused catalog/planning/preflight tests. System, migration drift, Compose configuration and whitespace checks passed. Tests cover exact/overflow budgets, 2/3/4 layouts, malformed policy and stored metadata, missing artifacts, restricted view access, GET-only/no-store responses and unchanged planning data. Independent review verified the CPU-overflow test fails when its guard is removed in an isolated process; malformed-language and extreme-exponent findings were fixed and rechecked. Next action remains a separate authenticated lifecycle controller: observed host inventory, transition resource admission, serialization, draining, readiness and rollback before live routing. The static report is not an activation permit and does not measure resources, verify artifact files, or validate transition overlap. Not deployed; physical microphone and full-host recovery gates remain open.

Speech deployment planning (`develop/speech-deployment-plans`): [admin guide](speech-deployment-plans.md). The implementation owner is the deployment-planning agent; the parent owns documentation and release checks, with a separate subagent reviewing the resulting diff. Deployment metadata and four fixed language/task slots describe intended assignments only. Empty initial slots preserve current live behavior. Sharing supports two bilingual, three mixed, or four separate deployments; referenced records are protected and incompatible edits rejected. No Docker action, host connection, health observation or live routing is introduced.

Verification: all 162 Django tests passed, including eight catalog/planning tests; migration drift and whitespace checks are clean. Independent review approved the implementation and reran focused tests. Removing the compatibility guard in an isolated test process caused both wrong-language and wrong-task cases to fail as expected. Tests also cover 2/3/4 deployment sharing, protected deletion, fixed slots, identifier validation and permission-limited parent edits. Not deployed. Next implementation is the private authenticated lifecycle controller with resource admission, shared ownership, draining, readiness checks and rollback; live activation must wait for that work. Remaining 0.4 physical microphone and full-host recovery gates stay open.

Speech-provider catalog (`develop/speech-provider-catalog`): [admin guide](speech-provider-catalog.md). Additive `model_providers` migration 0002 creates provider and model/voice metadata, with task/language/architecture, optional pinned-image/checksum drafts, resource budgets and licensing notes. Admin exposes provider records with language checkboxes and model/voice inlines. Catalog starts empty and has no live activation, endpoint change, image pull or Docker action. Parent owns final implementation/tests/docs after initial implementation agent reached usage limit; an independent reviewer checks the diff before merge.

Verification: 157 Django tests passed, system/migration checks and diff checks clean. Focused regression checks cover draft/pinned references, resource bounds, staff permissions, invalid inline languages, unsaved parent validation and permission-limited language removal. Remove incompatible child records in a separate save before removing provider language support. Release scope is catalog only; remaining 0.4 microphone/full-host recovery gates and full 0.5 switch acceptance stay open. Next implementation: deployment records and unique language/task selection planning, followed by a separate authenticated lifecycle controller with resource admission and rollback.

Off-host database/application recovery (`develop/offhost-recovery`): [procedure and result](offhost-recovery.md), [sanitized evidence](offhost-recovery-results.json), and `scripts/verify_recovery.py`. A read-only online SQLite snapshot from the ARM64 server was transferred over SSH to a pre-restricted Windows folder; SHA-256 matched. A separate disposable restore passed integrity/foreign-key and source-count checks across 24 tables, migration/system checks, English/Polish page/chat starts and a fictional booking/idempotent replay. Probe writes rolled back and the original backup stayed unchanged. The verifier took 2.69 seconds, excluding preparation/transfer; no RTO/RPO claim. Two fictional tests passed including optimized Python; CI now includes them. Independent pre-execution review verified read-only source, explicit connection closing, network blocking, clean configuration and redacted output.

Temporary snapshots/restored copies were removed locally and from both server temporary locations. Production container IDs remained identical and all services healthy; no delivery was attempted. The workstation's low free memory meant this was an in-process Django drill, not a full Docker/speech/credential/TLS rebuild. No production deployment is required. Next action: full replacement-host recovery when sufficient resources are available, or the consenting-staff physical microphone protocol. Keep the full 0.4 recovery gate open.

Deployed queue validation (`develop/queue-load-validation`): [two-minute report](queue-load-validation.md) and [raw results](queue-validation-results.json). The unchanged runner used isolated copies of deployed `cdea163` images for 120 seconds (122.23 seconds including final request). All 68 Piper/all 58 Vosk requests succeeded, with p95 including waiting 5.49/4.77 seconds; 39 fictional bookings completed at session p95 162.7 ms. Exact clients/bookings/pending counts matched, no dispatches/admin accounts or OOM events occurred. Production health had zero errors in 282 samples; container identity/start times/health were unchanged. All staging containers/network were removed. No runtime change or deployment is required. A [physical microphone protocol](microphone-evaluation.md) is ready for consenting staff using fictional data; no physical results are claimed. Next action: execute that human-operated check or perform the remaining off-host recovery drill, rather than repeating short synthetic runs. Long-term stability and public mixed-browser speech load remain unproven.

Bounded speech queue, [PR #36](https://github.com/michalfrackowiak/hotel-ai/pull/36), merged and deployed as `cdea1634bb18b7e1a3b932ccd6281423150c8bd7`: [behavior and candidate results](speech-queue.md). Piper/Vosk each allow one active and one waiting request across both languages, with a three-second queue deadline and retryable 429 for overflow/expiry. Disconnected direct-runtime waiters are removed; active inference is not interrupted. Django caps each engine at two outbound calls and all speech at three, preserving one of four deployed Gunicorn threads. Browser busy handling stops capture, restores the complete question and focuses typing without automatic retries or conversation changes. Synchronous web-to-runtime cancellation remains limited and is documented.

Verification: 154 Django tests, four real threaded HTTP runtime tests with fake models, JavaScript syntax and migration checks passed. Independent review identified and verified fixes for aggregate web-thread admission and partial-caption restoration. Chromium component simulations verified bilingual ASR/TTS busy feedback, microphone stop, input focus, no automatic retries and manual restart. Candidate ARM64 mixed staging completed 20 fictional bookings; all 34 Piper/all 30 Vosk requests succeeded, at p95 including queue wait 5.47/4.76 seconds. Production health had no errors and identities were unchanged; all staging containers/network removed. Tests cover overflow, timeout, peer disconnect and exception recovery independently of the all-success paired staging run. Release verification: [CI passed](https://github.com/michalfrackowiak/hotel-ai/actions/runs/43847403503), the merge was verified against origin/main, and the server marker matches it. Web/Piper/Vosk were deployed together; migration/system checks and public EN/PL Piper/Vosk silence checks passed. Contact readback, WAV generation, negative correction and reset also passed without final booking approval. All three containers are healthy. Temporary candidate images/files were removed; previous images are retained as `hotel-ai-before-queue:web`, `:piper` and `:asr` for rollback. Next evaluation: longer queue-loaded sessions and physical microphone tests; retain one active inference and current resource caps.

Version 0.4 bounded mixed-load increment (`develop/sustained-staging-load`): [report](staging-mixed-load.md), [raw results](staging-mixed-load-results.json), and `scripts/benchmark_mixed_load.py`. The 60-second paced workload completed in 61.07 seconds including the final in-flight request. Twenty isolated fictional booking sessions completed (10 EN/10 PL) with matching clients and pending confirmations; no dispatches or admin accounts were created. Session p95 was 105.5 ms and final approval p95 43.4 ms. Paired speech requests produced 27 Piper successes/27 busy responses and 24 Vosk successes/24 busy responses. Lifetime peak memory was 438.3/333.8/69.8 MiB for Piper/Vosk/web, with no memory-limit or OOM events. Production health had zero errors across 163 samples; IDs/start times/health were unchanged. All staging containers, the internal network and temporary host files were removed.

Verification: independent safety review approved the runner before host execution, three offline tests passed and were added to CI, and the reviewer independently recomputed the raw metrics and pass/fail result. The uploaded and repository runner SHA-256 matched. Staging used the deployed `a43629d` image with fresh tmpfs SQLite, no production secrets/mounts/network attachment, no host ports, and half-CPU limits per worker. This is a bounded paced workload, not maximum capacity or long-run stability; it does not measure real microphone accuracy. No runtime deployment is required. Next action: evaluate a bounded one-request speech queue with deadlines/cancellation and recoverable busy feedback, while physical-microphone, uncached startup and off-host restore checks remain separate 0.4 gates. Retain current production inference concurrency and resource limits.

Contact confirmation increment, PR [#33](https://github.com/michalfrackowiak/hotel-ai/pull/33), merged and deployed as `a43629d607e0076824bc4e65d9ce11d722ad8bfd`: [behavior and rollback](contact-confirmation.md). English and Polish email/SMS contacts now reach a pending readback stage before any client, booking or confirmation record is created. Explicit current-revision approval proceeds through existing availability, price and idempotency checks. Negative responses, replacement contacts, delivery changes and reception requests cannot reuse the previous candidate. Saved legacy drafts also receive contact readback. Migration 0007 seeds editable bilingual confirmation prompts.

Verification: all **149 Django tests** passed locally, including signed phone callbacks/replays, stale approvals, contact correction, final availability/price changes, legacy prompt overrides, baseline rejection fixtures and bounded spoken readback. Django system/migration checks, JavaScript syntax and diff checks passed. Independent code review found a legacy prompt-metadata issue; it was fixed and regression-tested. Chromium exercised English and Polish against an isolated local database with simulated microphone/worklet and speech playback: exact contact alongside spoken captions, single transcript, typed fallback stopping tracks and ignoring late ASR, correction, reload, delivery change, uncertain response, and final approval. Two final SMS bookings were created only after approval; no earlier email destinations were written. This does not replace a physical microphone or live telephone check.

Release verification: [CI](https://github.com/michalfrackowiak/hotel-ai/actions/runs/43840243902) passed and the squash merge was verified against `origin/main`. The live server marker matches the merge. A private mode-600 SQLite backup at `/app/data/pre-contact-confirmation-ca543c9.sqlite3` passed integrity checking before deployment. Migration and Django checks passed. Public English and Polish readback, exact candidate display payload, Piper WAV generation, negative correction and reset passed using fictional contacts without final booking approval. Bilingual Piper/Vosk silence smoke passed. Web, ASR and Piper are healthy; only web was recreated and temporary release files were removed. Older images cannot interpret pending `contact_confirm` drafts; follow the documented rollback handling rather than blindly restoring the database. Next development action: continue the remaining 0.4 physical-microphone and sustained mixed-load evaluation before the per-language provider switch controller. No recognition accuracy claim is made by this confirmation feature.

Version 0.4 staging increment: [capacity report](staging-speech-capacity.md), [raw results](staging-capacity-results.json), and `scripts/benchmark_capacity.py`. Two temporary isolated speech containers became ready in 1.60/1.74 seconds with cached images. Each of twelve overlap pairs produced one success and one HTTP 429. Cgroup peaks were 258 MiB Piper / 321 MiB ASR during short synthetic load; these are not long-run maxima. Web-health sampling had no errors. All staging resources were removed and production IDs/start times/health were unchanged. Keep one inference per engine and assess a bounded deadline-aware queue before increasing admission. [Recognition findings](speech-recognition-findings.md) prioritize explicit contact readback/confirmation and editable fallback. Remaining 0.4 work includes sustained/mixed booking load, physical microphone evaluation, uncached startup and off-host recovery.

Version 0.4 first baseline increment: [hardware and speech report](hardware-speech-baseline.md), [raw synthetic results](speech-baseline-2026-11-15.json), and `scripts/benchmark_speech.py`. The ARM64 server has ample idle memory/disk; the connected Intel MacBook running Windows has 8 GB RAM and low free memory. All 24 private sequential speech cases completed (44 HTTP requests). Semantic success excluding silence was 8/10 EN and 7/10 PL; spoken email failed all four trials and Polish arrival failed once. An isolated SQLite backup passed integrity and write/read checks. No booking writes or service restarts occurred. Full 0.4 acceptance remains open for staging concurrency/cold start/peak resources, real microphone speech, off-host service restore, and separately used host inventory. Next action: prioritize email/Polish arrival accuracy, then measure staging load before implementing the provider switch controller.

Planning update: [next versions 0.4–1.0](next-versions-roadmap.md) defines the upcoming processing stages, dependencies, hardware evaluation and acceptance gates. No runtime changes are included. The next implementation action is release 0.4 hardware inventory and speech benchmark, followed by the per-language provider catalog and switch controller.

Parser configuration and stay extraction, PR [#28](https://github.com/michalfrackowiak/hotel-ai/pull/28), merged as `ca543c9` and deployed to the [public reception](https://92.5.19.10/). **Reception → Parser configuration** controls the English and Polish numeric date order and accepted ISO, slash, dot, dash, yearless, and two-digit-year forms. The arrival parser accepts check-in and check-out dates together, including “check in 12/28/2026 and check out 01/02/2027” and “przyjazd 28 grudnia a wyjazd 2 stycznia.” Parser sample review remains available under **Reception → Parser training samples** for staff corrections reused on matching inputs. See [parser training and configuration](parser-training.md).

Browser speech training has been retired. Voice transcription still works, but incoming audio is no longer stored and the sample queue, admin audio review, and export are removed. Migration 0006 dropped the old speech sample table. The speech-expiry systemd timer and its retired source files were removed. A private SQLite backup is stored at `/app/data/pre-parser-admin-expansion-2d14274.sqlite3` with mode 600; its `quick_check` passed.

All 142 Django tests and Django system and migration checks passed in CI. Local Python compilation, JavaScript syntax checks, and whitespace checks passed. Independent static review approved the parser, privacy filters, migration, and invalid-checkout handling. Live English and Polish Piper/Vosk smoke checks passed after deployment. The app, ASR, and Piper containers are healthy.

## Previous milestones

Voice and chat synchronization, PR [#27](https://github.com/michalfrackowiak/hotel-ai/pull/27). The default chat text follows the voice script, voice playback captions appear segment by segment, recognized guest replies appear once, and contextual answer buttons support dates, durations, guest counts, and room selection.

Parser training, PR [#26](https://github.com/michalfrackowiak/hotel-ai/pull/26). **Reception → Parser training samples** lists original English and Polish chat and voice inputs, parser results, and the success flag. Staff can save validated corrections. Rules apply to matching input, source, language, and step. See [parser training](parser-training.md) for examples, activation, and retention. Live deployment and parser-training activation were completed in later milestones.

All 153 Django tests and migration and JavaScript checks passed. Chromium verified saving a correction in admin and using it for the next matching reply, with the expected room capacity and stay price. At that milestone, deployment and parser-training activation were still pending; PR #27 later deployed and enabled them.

Booking scenario editor, PR [#25](https://github.com/michalfrackowiak/hotel-ai/pull/25). Staff can edit the English and Polish chat and voice wording in the private admin, add ordered voice segments, and set pauses in seconds. The editor validates the placeholders used to display room options, prices, dates, guest counts, and references. See [booking scenario editor](scenario-editor.md).

All 137 Django tests and migration and JavaScript checks passed. The seeded catalog and admin tests cover staff permissions, separate chat and voice settings, validation, and restoring defaults. Browser audio tests cover per-segment speech and a rejected stale audio request after editing. Phone webhook tests cover configured speech and pauses.

Voice arrival pauses, PR [#24](https://github.com/michalfrackowiak/hotel-ai/pull/24). English browser voice and phone say the resort address, pause for two seconds, and ask for dates with a five-second listening window. Polish goes straight to the first date prompt. Silence brings up the receptionist option and a second five-second window in both languages. The second timeout follows the existing staff handover path.

All 127 Django tests, system checks, migration checks, and JavaScript syntax checks passed. Independent Chromium playback with Piper measured English gaps of 2.02 and 5.03 seconds between clips, confirmed both listening windows, and reached handover after silence. Signed phone tests verify prompt order and timing in the webhook responses. Live phone calls remain a manual check.

Browser speech training, PR [#23](https://github.com/michalfrackowiak/hotel-ai/pull/23), shipped as an earlier milestone and was retired in the latest change. Its audio storage and admin review features are no longer active.

The 60-utterance synthetic benchmark favored the existing English model for latency. The larger Vosk 0.22-lgraph decoded one additional booking answer correctly, with 3.94 s median latency versus 1.06 s for small 0.15. The benchmark used x86-64 Docker. All 123 Django tests passed, including staff authorization, bounded export, intake opt-in, stale revisions, correction reuse, and expiry. The live site still needs deployment and activation of training.

Noisy stay dates, PR [#22](https://github.com/michalfrackowiak/hotel-ai/pull/22). Chat, browser voice, and phone can extract a stay from one English or Polish message. “From tomorrow for three days” and “od jutra na trzy dni” set arrival to tomorrow and departure three days after arrival, even with extra words. The reception reads both dates back before asking for the guest count. When a recognized arrival has conflicting durations, reception asks for departure.

All 110 Django tests, system checks, and migration checks passed. Independent Chromium verification used Piper, AudioWorklet capture, and Vosk with synthetic English and Polish utterances. Both languages advanced from the noisy arrival reply to the guest-count prompt and quoted three nights at the expected rate.

English web greeting. The [English reception](https://92.5.19.10/?lang=en) opens chat and browser voice with “Hi, this is Neptun Resort Jastrzębia Góra.” followed immediately by the arrival question. Existing drafts at the old opening pick up the greeting when reopened. All 103 Django tests, the system check, and the migration check passed.

English web entry, PR [#20](https://github.com/michalfrackowiak/hotel-ai/pull/20). The English page starts new chat and voice conversations at Step 2.b and uses the same entry point after **Start over**. The Polish page starts at the bilingual greeting. Returning guests resume an in-progress booking, and older English welcome drafts advance directly to the arrival prompt on refresh.

All 102 Django tests passed, including language selection, reset, recovery from an older draft, and English voice playback.

Resort Neptun scenario wording and timing, PR [#19](https://github.com/michalfrackowiak/hotel-ai/pull/19). The attachment's bilingual greeting is a separate step with a two-second language selection window. The localized arrival prompt starts a ten-second handover window in visible chat or while voice is listening. Piper uses each language's voice in the greeting. Vosk recognizes the English selection in the Polish opening and continues with the selected language.

The shared flow uses the supplied prompts through room selection, a tentative booking after consent, and the selected contact detail. A bare checkout number means nights, while an ordinal means a calendar day in the current month. The confirmed booking has a reference before delivery completes. The scenario's closing reports an email or SMS sent after provider acceptance. The fallback gives the booking reference and the available status when dispatch is pending or unverifiable. The server still needs live delivery settings and a staff phone destination.

All 98 Django tests, migration checks, and JavaScript syntax checks passed. Independent Chromium verification measured 2.35 seconds from greeting to arrival and 10.02 seconds from arrival to staff handover. An AudioWorklet test used Piper and Vosk to recognize “English” in the Polish greeting, then “tomorrow” in the English arrival prompt.

Omnichannel booking, PR [#18](https://github.com/michalfrackowiak/hotel-ai/pull/18). Chat, browser voice, and the phone connector share the bilingual booking flow. Staff respond to browser handovers in Django admin under **Staff handovers**. See [booking confirmations](booking-confirmations.md) to configure SMTP and SMS dispatch and [phone booking](phone-booking.md) to configure the transfer destination.

The flow accepts relative and yearless dates, ordinals, and stay durations. Guests choose a quoted room and confirm before providing one contact detail. Confirmation and the delivery request commit together. The guest receives the reference immediately. Existing drafts past arrival can finish with their original step order.

Django system and migration checks, all 86 tests, and JavaScript syntax checks passed. Independent reviews covered the shared flow, browser inbox and voice, signed phone callbacks, and delivery queue. Playwright completed an English chat booking, a Polish browser voice booking with simulated speech, and the chat inactivity handover. A file-backed SQLite check with eight workers submitted one confirmation. The private Compose worker reached Twilio over HTTPS with a simulated sender configuration.

Neptun browser scenario, PR [#17](https://github.com/michalfrackowiak/hotel-ai/pull/17). New browser drafts began in Polish, offered English, quoted room choices, and collected contact details after explicit consent.

Room availability. The public browser tab searches the existing inventory and shows nightly and total PLN prices. Selecting a room opens a prefilled form. Signed offers expire after 30 minutes and belong to the browser session. Confirmation reuses the booking service to check capacity, availability, and price. Repeated submissions of an identical form return the same confirmation number.

My booking. The reception has English and Polish booking lookup. Guests submit the confirmation number from their receipt and see the room, dates, guest count, and booked price. The lookup uses a CSRF-protected form, keeps the number out of the URL, and returns uncached responses. Nginx publishes the lookup on the guest listener with the reception rate limit.

Checkout question. After check-in, the reception asks how long the guest will stay or when they plan to check out. The prompt and retry give a supported example in English and Polish. Guests can supply a checkout date or an existing relative expression such as “in three days” or “za trzy dni.” Converting lengths measured from check-in remains pending.

Relative checkout. The shared date parser accepts relative day and week offsets in English and Polish, measured from the current date in Europe/Warsaw. After accepting checkout, the reception reads back both dates before asking how many guests are staying. Regression tests cover “tomorrow” followed by “in three days” and its Polish equivalent across a year boundary. The yearless and one-sentence stay parser work remains open.

Public microphone transcription. The original browser speech service could fail after Piper finished its greeting. The public reception now captures audio during each listening turn and sends bounded PCM to Django. Django matches the session revision, uses the conversation language, and relays the samples in memory to an internal Vosk service. Other deployments may continue to use their browser speech service. See [browser voice booking](browser-voice.md) and the [server deployment guide](server-deployment.md).

All 56 Django tests passed. The native ARM64 stack loaded both Vosk models and kept the Piper and Django services healthy. Independent Chrome tests fed prerecorded microphone replies through the public HTTPS page, the audio worklet, and Vosk. “Tomorrow” and “jutro” both advanced the conversation to checkout. Permission denial kept chat available. Stopping a session released the microphone and ignored a late transcript. Physical microphone recognition on the target browser remains a manual check.

Public browser access. Nginx on the Ubuntu host forwards the reception and its static files to Django on loopback. [HTTP](http://92.5.19.10/) redirects to the [HTTPS reception](https://92.5.19.10/). The host firewall allows inbound TCP 80 and 443 before the Oracle image's reject rule. Certbot renews the short-lived IP certificate with HTTP webroot validation and reloads Nginx through its deploy hook. The HTTPS admin login is public and authentication-protected; the booking API and phone callback paths remain behind their private or separately configured listeners. See the [server deployment guide](server-deployment.md).

External requests verified the redirect, trusted TLS, valid browser-style CSRF requests and rejection of cross-origin requests, English and Polish Piper WAVs, secure cookies, and public 404s for private endpoints. Independent Chrome checks played the real Piper replies using simulated microphone recognition. All 52 Django tests passed.

Split deployment and lightweight speech, PR [#10](https://github.com/michalfrackowiak/hotel-ai/pull/10). The Ubuntu 26.04 ARM64 host runs the `hotel-ai` Compose project from `~/hotel-ai`. Docker Engine 29.9.2 and Compose 5.6.1 were already installed. Django runs with debug disabled on the server's loopback port 8080. Piper shares a private Docker network with Django and uses the server's ARM CPU to synthesize English and Polish prompts. The MacBook connects over SSH and handles microphone capture and playback in Chrome. The server seeded demo inventory into a fresh SQLite volume. See [server setup](server-deployment.md).

All 52 Django tests passed, and an independent review checked Compose isolation and the session-bound audio route. The native ARM64 smoke returned 5.48 seconds of English audio in 1.07 seconds and 7.47 seconds of Polish in 1.42 seconds through Django. Piper used about 341 MiB after the smoke. The release image explicitly grants the non-root service read access to the downloaded model files. Chromium played two live prompts in each language through the SSH tunnel with simulated microphone recognition, and it handled offline Piper and stale revisions. The server also passed admin login and authenticated rate checks.

The Piper deployment supersedes the ZONOS3-Mini experiment in [PR #9](https://github.com/michalfrackowiak/hotel-ai/pull/9). Keep using the built-in conversation parser for the private demo. Hotel-ai uses a dedicated project and does not require Coolify.

Inbound phone connector, PR [#8](https://github.com/michalfrackowiak/hotel-ai/pull/8). An optional Gunicorn service accepts signed Twilio voice webhooks and shares the browser reception's SQLite booking database. The caller chooses English or Polish by keypad, hears the quote, and confirms the booking by voice. Phone calls use the built-in parser so each callback has time to finish within the Twilio deadline. See [phone booking setup](phone-booking.md) for exact configuration, call routing, and the live smoke test.

All 44 Django tests passed. Independent review verified the separate listener's route restrictions and sent eight simultaneous signed confirmations against file-backed SQLite. The callbacks returned one shared reference and created one booking. A live Twilio call and carrier route are still pending.

Alpha verification, PR [#7](https://github.com/michalfrackowiak/hotel-ai/pull/7). A fresh Compose checkout verified local startup, dependency and migration checks, all 31 tests, and the reception, booking API, and admin paths. CI checks both language routes and chat and voice assets. A warmed local Ollama model extracted guest counts in both languages. See [alpha verification](alpha-verification.md) for the commands and the manual integration checks.

Room calendars, PR [#6](https://github.com/michalfrackowiak/hotel-ai/pull/6). A room can publish confirmed stays as all-day busy events without guest details. Django remains the source of availability. The optional worker uses a stable event ID and a durable retry record. An independent eight-worker SQLite probe produced one Google API attempt with simulated credentials and transport. A live Google Calendar test is pending. See [calendar setup](room-calendars.md).

Browser voice, PR [#5](https://github.com/michalfrackowiak/hotel-ai/pull/5). The guest can start a voice session in English or Polish. Voice reads the current prompt and submits microphone transcripts through the same chat flow. Chromium with simulated speech completed real reservations in both languages and exercised microphone denial, reset, and text fallback. A physical microphone and speaker still need a manual check. See [browser voice setup](browser-voice.md).

Model configuration, PR [#4](https://github.com/michalfrackowiak/hotel-ai/pull/4). Django admin switches among the built-in parser, a hosted OpenAI-compatible model, and Ollama. The selected provider interprets date and guest-count messages the local parser cannot read. The hosted URL and API key live together in deployment configuration. See [provider setup](model-providers.md).

Bilingual booking chat, PR [#3](https://github.com/michalfrackowiak/hotel-ai/pull/3). The homepage offers English and Polish reception chat. The server saves one conversation per Django session. Each turn uses a revision so a stale request cannot confirm a newer offer. A confirmed reservation returns the existing booking reference on retry.

All 19 Django tests passed. Chromium completed bookings in both languages, recovered from an interrupted request and stale tabs, and checked narrow mobile layouts. Eight simultaneous confirmations against a disk-backed database returned one booking reference and wrote one reservation.

Booking engine, PR [#2](https://github.com/michalfrackowiak/hotel-ai/pull/2). Django 5.2 runs in Docker with a persistent SQLite volume, the demo inventory, a local administrator seed, and bearer-authenticated availability and confirmation endpoints. See the [booking API](booking-api.md) for the HTTP contract. In-process callers can use `bookings.services.available_rooms` and `confirm_booking`.

Verification passed for Django checks, migration drift, and nine tests. A fresh Compose stack passed the seed, admin login, rate, authentication, and booking checks. A saved reservation survived container recreation. Independent review tested twelve concurrent callers against disk-backed SQLite and observed one booking for duplicate requests and one booking for overlapping requests.

Development tooling shipped in PR [#1](https://github.com/michalfrackowiak/hotel-ai/pull/1). Both repository MCP servers initialized in Codex on Windows. The project owner authorized opening and merging reviewed milestone PRs. See [tooling research](tooling-research.md) for the Claude-Mem evaluation and external sources.

## Next action

Browser outcomes from welcome through contact review and receipt now resolve against the pinned scenario version on develop/scenario-transition-dispatch. The engine checks the approved contact route before atomic booking creation. Receipt polling uses stored provider status and preserves the booking reference even if a receipt edge is missing. Independent source review passed. Scenario step drafts now expose per-outcome chat wording and timed voice segments for existing retries, offer outcomes, room options, contact readback and validation, and receipts. Overrides render from the pinned version and appear in the publication review. Draft chat steps and shared templates can also customize existing arrival, departure, guest-count and room suggestion labels. The browser sends the same canonical answers and the publication review shows the label changes. Chat drafts can also set display labels for changing to English, quote and contact decisions, choosing email or SMS, and changing the delivery method. Each button sends its existing answer. The pinned arrival input setting can require both stay dates before moving on. Chat and transcribed replies follow the same requirement, and single-date suggestions are hidden when it applies. Draft step retry limits count consecutive approved browser retry outcomes and can hand over to reception when the limit is reached. Existing versions keep their default retry behavior. Arrival, departure, guest count, room selection, quote decisions, delivery choice, email, phone and contact confirmation can configure a pinned browser voice silence window. At the six newly supported steps, final silence still stops voice and leaves chat available. The Polish welcome also accepts a pinned browser voice silence window. It retains the usual timeout to arrival, the two-second default when no setting applies, and the independent chat timeout. Independent source review and the whitespace check passed. The combined reception reads it from its pinned chat version during microphone turns. The Polish welcome, arrival, departure, guest count, room selection, delivery choice, email and phone steps support an opt-in button that skips the rest of the spoken prompt and starts listening. Quote and contact review retain their spoken prompts. The Polish welcome and arrival can end browser voice after the final unanswered listening window and keep the same step open for chat. The simulator distinguishes the final voice window from chat inactivity so staff can preview both outcomes. Arrival, departure and guest-count steps can opt out of model parsing fallback on the pinned browser version. The built-in parser still applies. A separate pinned setting controls staff-reviewed parser corrections for arrival, departure, guest count, room selection, email entry, and phone entry. The Polish welcome uses the arrival policy when it reaches parser review. Existing parser sample recording stays active when globally enabled, and the simulator respects the setting for fictional corrections. Admin scenario versions have a read-only flow overview of ordered steps and outcomes with entry and terminal markers and publication graph validation. Inheriting drafts reuse the publication merge rules without writing rows. The flow overview can simulate one bilingual browser arrival, departure, or guest-count reply using the built-in parser, effective graph, and chat and voice rendering. Departure uses a fictional arrival tomorrow. Guest counts use a fictional two-night stay and deterministic room offers without accessing live availability. The simulator also previews bilingual room selection and quote approval or decline using the same fictional two-night stay for two guests. The quote starts with the first fictional room. The simulator also previews delivery choice and email or phone entry on an accepted fictional quote, stopping at contact review. The simulator also previews bilingual email and SMS contact review with fictional contacts. Approval follows the approved graph edge and renders the initial receipt with a fictional booking reference without creating a booking or sending a message. The receipt preview also uses fictional email and SMS delivery states for waiting, accepted, pending at deadline, and unverified outcomes. It shares the live receipt transition and rendering path without reading delivery records or calling providers. The simulator also previews Polish welcome timeout and English and Polish arrival timeout. It uses the real server route for chat inactivity or ordinary final voice silence and shows the same arrival step for the browser-only Continue in chat setting. Reply previews can also start with a fictional consecutive retry count below the effective step limit. The simulator uses the live retry counter and previews the handover transition when the next reply reaches the limit. No handover is created by a preview. Arrival, departure, and guest-count previews can apply a fictional parser correction using the same review and runtime validation as live corrections. The preview reads no stored samples and saves no rules. Arrival, departure, and guest-count previews can also use an explicit fictional model result after a built-in parser miss if the selected version allows fallback. No model provider is called. The simulator also previews Polish welcome replies using the approved welcome edges and the effective arrival parser settings, including fictional model results and corrections. Selecting English at welcome or arrival previews the built-in English arrival prompt. Legacy English prompt overrides are outside this preview. Independent source review and the whitespace check passed. Continue version 0.6 with broader simulator parity and remaining parser and timeout controls. Automated coverage now exercises pinned room, email and phone correction policies and the admin simulator's language switching, voice-to-chat timeout, bilingual stay extraction, fictional parser policies and retry handover. The existing prompt catalog regression also caught a versioned-only retry listed in the legacy catalog, which was fixed. Independent review, the full Django suite, and the migration drift check passed. Continue the remaining roadmap work before milestone release verification. Version 0.4 still needs physical microphone evaluation on the target MacBook, uncached startup evidence and a full replacement-host recovery drill. The sustained mixed-load benchmark and its report are on the separate `develop/sustained-mixed-load` branch. Keep provider-switch and recovery actions disabled until their own production review and rehearsal.

## Recovery timeout regression fixture

The test now sends a real authenticated recovery request to a loopback
fixture, simulates an expired parent wait after the request is received,
and confirms that a manual retry sends the identical request. This removes
a race between Python startup and the former subsecond test timeout.
All 17 focused tests passed, including seven independently rerun tests.
