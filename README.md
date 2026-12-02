# Hotel-ai

Hotel-ai is a bilingual hotel reception application for making room reservations in English and Polish. It combines a Django booking engine and staff admin with browser-based chat and voice. Optional model integrations can help interpret free-form dates and guest counts; the built-in parser works without a model provider.

## Capabilities and architecture

- Guests can switch between dedicated chat and voice pages while keeping their booking draft. They can review and edit recognized replies, choose dates with the date picker, and check the quoted stay and price before confirming. Guests who request reception from the voice page continue in chat with staff.
- Django manages room inventory, nightly prices, reservations, guest conversations, and staff workflows. Staff can edit and publish booking scenarios, review parser corrections, and manage handovers and confirmation delivery.
- Optional integrations include hosted OpenAI-compatible models or Ollama, Piper speech generation and Vosk recognition, Google Calendar synchronization, email or SMS confirmations, inbound phone booking, and Google guest sign-in. Each integration requires its own configuration; see the linked setup guides below.
- The core application is a Django service with SQLite persistence. Docker Compose provides the local web service and separate overlays for optional services. The `reception`, `bookings`, `guest_accounts`, `telephony`, and `model_providers` Django apps cover guest and staff workflows; `speech_controller` contains the separate speech-routing and operations controller.

## Run the reception locally

Copy `.env.example` to `.env`. Set `BOOKING_API_KEY` to a private random value to enable the booking API. To create a demo administrator, set `HOTEL_DEMO_ADMIN_USERNAME` and choose a local-only `HOTEL_DEMO_ADMIN_PASSWORD`. Keep `.env` private and do not commit credentials.

```sh
docker compose up --build --wait
docker compose exec web python manage.py seed_demo
```

Open [Hotel-ai reception](http://127.0.0.1:8080/) and choose **English** or **Polski**. The chat asks for dates, guest count, and contact details, then shows the room and total before asking you to confirm. A confirmed stay appears in Django admin with its booking reference.

Click **Start voice booking** to talk to the same reception and hear its replies. See [browser voice setup](docs/browser-voice.md) for microphone access and spoken confirmation.

For a separate Linux server, see the [server deployment guide](docs/server-deployment.md) for Django, Piper, and the public HTTPS reception. Use the SSH tunnel for private administration.

The chat works with the built-in parser by default. To interpret more free-form dates and guest counts, [configure a hosted model or Ollama](docs/model-providers.md) in Django admin.

Optional integrations are configured separately: [room calendars](docs/room-calendars.md), [phone booking](docs/phone-booking.md), [email and SMS confirmations](docs/booking-confirmations.md), and [Google guest sign-in](docs/google-guest-signin-readiness.md).

Open [Django admin](http://127.0.0.1:8080/admin/) to manage the room inventory and nightly prices and inspect confirmed bookings. The seed creates `ROOM-2` for up to two guests at PLN 120.00 per night and `ROOM-6` for up to six guests at PLN 200.00 per night. Re-running the seed preserves existing prices and administrator credentials. A Docker volume persists the SQLite database.

The admin homepage links to workflows available to your staff account. Use **Room inventory** to pause new reservations for a room, **Reservations** to filter arrivals and departures by the hotel’s local date, and **Date parser settings → Preview dates** to try a fictional Polish or English reply using saved settings. The private admin also contains tools for staff handover, scenario authoring and publication, parser review, and optional speech operations; access depends on the staff account's permissions.

Staff with scenario access can preview fictional bookings in the simulator using typed or transcribed replies. Scenario drafts can customize chat prompts, spoken segments, and wording for supported outcomes such as retry limits and guest-requested handover. Staff with publication access can review and publish a draft or roll back to a previously published version. Active browser bookings keep their pinned version. See the [scenario version guide](docs/scenario-version-records.md).

See the [booking API reference](docs/booking-api.md) for availability and confirmation requests. Compose runs the Django development server on `127.0.0.1`, with `DJANGO_DEBUG=1` by default to serve the admin assets. Set `HOTEL_PORT` in `.env` if port 8080 is in use.

```sh
docker compose exec web python manage.py check
docker compose exec web python manage.py makemigrations --check --dry-run
docker compose exec web python manage.py test
```

The GitHub Actions checks also exercise isolated speech-controller and recovery tools, Compose configuration, and a hosted browser parser rehearsal. See [the workflow](.github/workflows/checks.yml) for the full check list.

## Google guest sign-in pilot

Guest sign-in is disabled by default. Guests can book without an account. The live Google sign-in pilot still needs a hotel-approved HTTPS hostname and a real browser verification run. See the [pilot setup and verification guide](docs/google-guest-signin-readiness.md).

Create a web application client in [Google Auth Platform Clients](https://console.cloud.google.com/auth/clients). Add the approved HTTPS origin, such as `https://reception.example.com`, under **Authorized JavaScript origins**. Include a non-default port if the deployment uses one. In Hotel-ai, set `HOTEL_GOOGLE_GUEST_HOST` to the bare hostname, such as `reception.example.com`. Set `HOTEL_GOOGLE_CLIENT_ID` to the public web client ID. This flow requires no OAuth client secret. Follow the guide to configure the pilot proxy and verify TLS and anonymous booking before setting `HOTEL_GOOGLE_GUEST_SIGNIN_ENABLED=1`.

Signed-in guests can open **My stays** to see recent bookings linked to their account. New chat and browser voice bookings are linked when the signed-in guest explicitly confirms. Earlier bookings remain available through **My booking** with their confirmation number.

## Development environment

Use Git, authenticated GitHub CLI, Docker with Compose, and Node.js 20 or newer for browser automation. Python 3.13 is useful for host-side checks. Clone the private repository with `gh repo clone michalfrackowiak/hotel-ai`.

- [`AGENTS.md`](AGENTS.md) describes the branch, review, and merge workflow.
- The [milestone roadmap](docs/roadmap.md) tracks acceptance and completion, the [next-versions roadmap](docs/next-versions-roadmap.md) describes planned releases, and the [handoff](docs/handoff.md) records the latest verified state and next action.
- [`.agents/skills/`](.agents/skills/) contains the installed project skills. Start a new Codex session if they do not appear in the skill selector.
- [`.codex/config.toml`](.codex/config.toml) configures Playwright MCP for isolated browser checks and OpenAI Docs MCP for provider and Codex references. In a trusted Codex project, use `codex mcp list` to inspect the configured servers. Node downloads the pinned Playwright MCP package when needed. Its first browser launch may also need a browser download.
- [`docs/tooling-research.md`](docs/tooling-research.md) records the evaluated tooling and the rationale for using a repository handoff as shared memory.

`main` holds merged milestones. Use `develop/<milestone>` branches and pull requests for development.

### Skill sources

- `code-review-and-quality`, `context-engineering`, and `incremental-implementation` come from [Agent Skills](https://github.com/addyosmani/agent-skills/tree/301b02b12bff98e4688e6984af6556802322bbde/skills). The MIT license and the referenced checklists are included. The handoff and completion guidance follows this project's authorized review and merge workflow.
- `gh-fix-ci` comes from [OpenAI's curated skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci) and includes its upstream license. Its workflow uses the project's existing authorization to fix and recheck failing milestone checks.

## Technology Stack

- **Language:** Python
- **Framework:** Django 5.2 (bookings, guest_accounts, reception, telephony, speech_controller apps), Gunicorn, Whitenoise, PyJWT
- **Integrations:** Twilio (telephony), Google API (calendar)
- **Speech stack:** ASR runtime (`asr_runtime/`), Piper TTS runtime (`piper_runtime/`), speech router — deployed as separate Docker Compose stacks (compose.*.yaml per service)
- **Model providers:** pluggable `model_providers/` module
