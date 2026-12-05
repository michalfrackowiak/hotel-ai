# Hotel-ai

**Hotel-ai** is a bilingual (English / Polish) hotel reception application. Guests book rooms through a conversational chat or voice interface in the browser, while staff manage room inventory, reservations, booking scenarios, and confirmation delivery from Django admin. The core booking engine works entirely without an external model provider; optional hosted models can interpret more free-form replies.

---

## Screenshots

| Voice booking | Room availability |
| --- | --- |
| ![Voice booking page](img/voice%20booking.png) | ![Room availability](img/check%20rooms.png) |

| Guest chat with stay summary | Staff admin |
| --- | --- |
| ![Chat booking](img/chat%20booking.png) | ![Admin](img/admin%20-%20hotel%20operations.png) |

---

## Table of contents

- [Features](#features)
- [Architecture](#architecture)
- [Technology stack](#technology-stack)
- [Quick start](#quick-start)
- [User guide](#user-guide)
- [Configuration](#configuration)
- [Optional integrations](#optional-integrations)
- [Running the checks](#running-the-checks)
- [Development workflow](#development-workflow)
- [Documentation index](#documentation-index)

---

## Features

- **Conversational booking** — guests reserve rooms through chat or voice. The reception asks for arrival and departure dates, guest count, and contact details, shows the room and total price, and asks for explicit confirmation before creating a reservation.
- **Voice input** — the same reception conversation is available as a spoken flow in the browser. Microphone audio is transcribed and the reception replies are spoken back to the guest.
- **Date understanding** — a built-in bilingual date parser handles direct replies, embedded date fragments, month abbreviations, relative dates, and year inference. Staff can review parser corrections and preview proposed changes before applying them.
- **Room inventory management** — staff manage rooms, maximum occupancy, and nightly prices. Availability and quotes are computed from the inventory.
- **Booking scenarios** — staff can author, preview, publish, and roll back versioned booking scenarios that customize prompts, spoken segments, retry wording, and handover behavior.
- **Staff handover** — conversations that need a human are routed to reception staff for review.
- **Confirmation delivery** — guests choose email or SMS readback for their booking confirmation; delivery outcomes are auditable in admin.
- **Optional guest accounts** — Google guest sign-in links bookings to a returning guest's account, with a **My stays** view.

## Architecture

Hotel-ai is a Django application with SQLite persistence, served by Gunicorn. Docker Compose runs the local web service, and separate Compose overlays start the optional services:

| Component | Description |
| --- | --- |
| `web` | The Django reception service: chat, booking engine, and staff admin. |
| `asr_runtime/` | Automatic speech recognition runtime for the voice flows. |
| `piper_runtime/` | Piper TTS runtime for spoken replies. |
| `speech_controller/` | Separate speech-routing and operations controller with its own admin tools. |
| `bookings` | Room inventory, reservations, prices, and availability. |
| `reception` | Guest-facing conversation flows and booking scenarios. |
| `guest_accounts` | Guest identity and linked stays. |
| `model_providers` | Pluggable model integrations (hosted OpenAI-compatible APIs or local Ollama). |
| `telephony` | Optional inbound phone booking via Twilio. |

## Technology stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.13 ([requirements.txt](requirements.txt)) |
| Web framework | Django 5.2 with Gunicorn and Whitenoise |
| Auth / tokens | PyJWT, Google Auth libraries, optional Google guest sign-in |
| Database | SQLite (persisted in a Docker volume) |
| Integrations | Twilio (telephony and SMS), Google Calendar API |
| Speech recognition | Vosk via the ASR runtime (`asr_runtime/`) |
| Speech synthesis | Piper TTS (`piper_runtime/`) |
| Speech routing | Separate operations controller (`speech_controller/`) |
| Model providers | Pluggable `model_providers/` module — hosted OpenAI-compatible APIs or local Ollama |
| Frontend | Server-rendered Django templates with browser JavaScript for chat, voice capture, and the date picker |
| Packaging & deployment | Docker, Docker Compose overlays (`compose.*.yaml`), systemd deployment for Linux servers ([server deployment guide](docs/server-deployment.md)) |
| CI | GitHub Actions ([checks.yml](.github/workflows/checks.yml)) — Django checks, tests, Compose validation, hosted browser rehearsals |

## Quick start

Copy the environment template, set `BOOKING_API_KEY`, and optionally create a demo administrator:

```sh
cp .env.example .env
docker compose up --build --wait
docker compose exec web python manage.py seed_demo
```

Open [Hotel-ai reception](http://127.0.0.1:8080/) and choose **English** or **Polski**. The chat asks for dates, guest count, and contact details, then shows the room and total before asking you to confirm. Click **Start voice booking** to talk to the same reception and hear its replies.

Keep `.env` private and do not commit credentials. The demo seed creates `ROOM-2` for up to two guests at PLN 120.00 per night and `ROOM-6` for up to six guests at PLN 200.00 per night. Re-running the seed preserves existing prices and administrator credentials.

## Configuration

Configuration is supplied in `.env`. See [`.env.example`](.env.example) for the full list of supported variables.

| Variable | Purpose |
| --- | --- |
| `BOOKING_API_KEY` | Private key that enables the booking API. |
| `DJANGO_SECRET_KEY` | Secret key for the Django deployment. |
| `DJANGO_ALLOWED_HOSTS` | Hostnames allowed to serve the application. |
| `HOTEL_DEMO_ADMIN_USERNAME` / `HOTEL_DEMO_ADMIN_PASSWORD` | Optional local-only demo administrator. |
| `HOTEL_MODEL_API_KEY` / `HOTEL_MODEL_BASE_URL` | Optional hosted model provider for free-form replies. |
| `HOTEL_GOOGLE_GUEST_SIGNIN_ENABLED`, `HOTEL_GOOGLE_GUEST_HOST`, `HOTEL_GOOGLE_CLIENT_ID` | Optional Google guest sign-in pilot. |
| `HOTEL_PHONE_PORT`, `HOTEL_TELEPHONY_PUBLIC_BASE_URL`, `HOTEL_TWILIO_AUTH_TOKEN`, `HOTEL_TWILIO_SMS_FROM` | Optional inbound phone booking and SMS confirmations via Twilio. |
| `HOTEL_SMTP_HOST`, `HOTEL_SMTP_PORT`, `HOTEL_SMTP_USER`, `HOTEL_SMTP_PASSWORD`, `HOTEL_CONFIRMATION_FROM` | Optional email confirmation delivery. |
| `HOTEL_SPEECH_CONTROLLER_URL`, `HOTEL_SPEECH_CONTROLLER_TOKEN` | Optional private speech-controller status in admin. |

## Optional integrations

Each integration is configured separately and is disabled by default:

- **Hosted models or Ollama** — interpret more free-form dates and guest counts. Configure them in Django admin; see the [model provider guide](docs/model-providers.md).
- **Browser voice access** — microphone permission and spoken confirmation setup: [browser voice](docs/browser-voice.md).
- **Public server deployment** — Django, Piper, and a public HTTPS reception on a separate Linux server: [server deployment guide](docs/server-deployment.md).
- **Room calendars** — publish room availability to Google Calendar. See the [room calendar guide](docs/room-calendars.md).
- **Phone booking** — reserve rooms over an inbound Twilio phone line. See the [phone booking guide](docs/phone-booking.md).
- **Private parser review** — optional staff parser-training tools, enabled with `HOTEL_PARSER_TRAINING_ENABLED=1`. See the [parser training guide](docs/parser-training.md).
- **Email and SMS confirmations** — deliver booking confirmations. See the [confirmation delivery guide](docs/booking-confirmations.md).
- **Google guest sign-in pilot** — link returning guests' bookings to their account. See the [pilot setup guide](docs/google-guest-signin-readiness.md).

## Running the checks

```sh
docker compose exec web python manage.py check
docker compose exec web python manage.py makemigrations --check --dry-run
docker compose exec web python manage.py test
```

The GitHub Actions checks also exercise the isolated speech-controller and recovery tools, Compose configuration, and a hosted browser parser rehearsal. See [the workflow](.github/workflows/checks.yml) for the full check list.

## User guide

### Guests

1. Open the reception and choose **English** or **Polski**.
2. Use **Room availability** to check open rooms for your dates, or go straight to **Reception**.
3. Chat or speak your dates and guest count. The reception replies with the available rooms and the total price.
4. Confirm the stay and choose whether to receive the confirmation by email or SMS.
5. Returning guests can sign in and open **My stays** to see recent bookings linked to their account. Guests who booked without an account can still find a stay through **My booking** with its confirmation number.

### Staff

- Open [Django admin](http://127.0.0.1:8080/admin/) to manage the room inventory and nightly prices and inspect confirmed bookings.
- **Room inventory** pauses new reservations for a room; **Reservations** filters arrivals and departures by the hotel's local date.
- **Date parser settings → Preview dates** tries a fictional Polish or English reply using saved settings.
- Staff with scenario access can preview fictional bookings in the simulator using typed or transcribed replies. Staff with publication access can review and publish a draft or roll back to a previously published version. See the [scenario version guide](docs/scenario-version-records.md).

## Development environment

Use Git, an authenticated GitHub CLI, Docker with Compose, and Node.js 20 or newer for browser automation. Python 3.13 is useful for host-side checks. Clone the private repository with `gh repo clone michalfrackowiak/hotel-ai`.

- [`AGENTS.md`](AGENTS.md) describes the branch, review, and merge workflow.
- The [milestone roadmap](docs/roadmap.md) tracks acceptance and completion, the [next-versions roadmap](docs/next-versions-roadmap.md) describes planned releases, and the [handoff](docs/handoff.md) records the latest verified state and next action.
- [`.agents/skills/`](.agents/skills/) contains the installed project skills. Start a new Codex session if they do not appear in the skill selector.
- [`.codex/config.toml`](.codex/config.toml) configures Playwright MCP for isolated browser checks and OpenAI Docs MCP for provider and Codex references.
- [`docs/tooling-research.md`](docs/tooling-research.md) records the evaluated tooling and the rationale for using a repository handoff as shared memory.

`main` holds merged milestones. Use `develop/<milestone>` branches and pull requests for development.

### Skill sources

- `code-review-and-quality`, `context-engineering`, and `incremental-implementation` come from [Agent Skills](https://github.com/addyosmani/agent-skills/tree/301b02b12bff98e4688e6984af6556802322bbde/skills). The MIT license and the referenced checklists are included. The handoff and completion guidance follows this project's authorized review and merge workflow.
- `gh-fix-ci` comes from [OpenAI's curated skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci) and includes its upstream license. Its workflow uses the project's existing authorization to fix and recheck failing milestone checks.

## Project map

The map below is generated with [Graphify](https://github.com/Graphify-Labs/graphify), which parses the codebase locally with tree-sitter and clusters it into subsystems. Regenerate it at any time with `graphify update .`; the interactive graph and full report are written to `graphify-out/` (gitignored) — open `graphify-out/graph.html` in a browser to explore.

```text
hotel-ai/
├── config/                  # Django project settings, URLs, and WSGI entry point
├── manage.py                # Django management entry point
├── requirements.txt         # Pinned Python dependencies
├── Dockerfile               # Web service image
├── compose.yaml             # Base Compose stack (web + SQLite volume)
├── compose.*.yaml           # Optional service overlays: ASR, Piper, telephony,
│                            #   confirmations, calendar, speech routing, server images
│
├── bookings/                # Room inventory, prices, reservations, availability,
│   │                        #   calendar sync, and confirmation delivery
│   ├── models.py            #   Rooms, prices, bookings, confirmations
│   ├── views.py / urls.py   #   Booking API endpoints
│   ├── calendar_sync.py     #   Google Calendar publishing
│   ├── confirmations.py     #   Email and SMS delivery
│   └── management/          #   seed_demo and worker management commands
│
├── reception/               # Guest-facing conversation flows and staff tooling
│   ├── views.py             #   Chat and voice reception endpoints
│   ├── scenario*.py         #   Versioned booking scenarios, publication, simulator
│   ├── parser*.py           #   Bilingual date parser and correction training
│   ├── voice.js             #   Browser voice capture and playback
│   └── reservations.py      #   Reservation selection and quoting
│
├── guest_accounts/          # Google guest sign-in and linked stays
│   └── google_identity.py   #   JWT identity verification
│
├── model_providers/         # Pluggable conversation model integrations
│   ├── calls.py             #   Hosted OpenAI-compatible and Ollama calls
│   └── controller_client.py #   Speech controller client
│
├── telephony/               # Inbound phone booking via Twilio
│
├── asr_runtime/             # Vosk speech recognition service (separate container)
├── piper_runtime/           # Piper TTS service (separate container)
├── speech_controller/       # Speech routing and operations controller:
│                            #   lifecycle, traffic gates, switching, recovery,
│                            #   and durable journals
├── deploy/                  # Nginx and systemd deployment configuration
└── scripts/                 # Provisioning, rehearsal, smoke-test, and benchmark tools
```

Graph analysis of the current tree found about 4,000 symbols connected by roughly 10,700 edges. The most connected abstractions — the core of the system — are the guest session handover flow, the routed speech traffic gate, the bilingual stay-input parser (`parse_stay_input`), the `Booking` model, the speech lifecycle backend, and `confirm_booking`.

## Documentation index

| Document | Contents |
| --- | --- |
| [Milestone roadmap](docs/roadmap.md) | Milestone acceptance and completion status. |
| [Booking API](docs/booking-api.md) | Availability and confirmation API reference. |
| [Model providers](docs/model-providers.md) | Hosted and local model configuration. |
| [Room calendars](docs/room-calendars.md) | Google Calendar publishing for rooms. |
| [Phone booking](docs/phone-booking.md) | Inbound Twilio phone reservations. |
| [Booking confirmations](docs/booking-confirmations.md) | Email and SMS confirmation delivery. |
| [Google guest sign-in](docs/google-guest-signin-readiness.md) | Pilot setup and verification. |
| [Browser voice](docs/browser-voice.md) | Microphone access and spoken confirmation. |
| [Scenario versions](docs/scenario-version-records.md) | Booking scenario authoring, publication, and rollback. |
| [Parser training](docs/parser-training.md) | Staff parser correction review. |
| [Server deployment](docs/server-deployment.md) | Django, Piper, and public HTTPS deployment on a Linux server. |
