# Imara Health & Wellness — EMR + Telehealth MVP

A minimal electronic medical record (EMR) system with integrated telehealth,
built with FastAPI (backend) and React + Tailwind CSS (frontend).

> **Important**
>
> - This project is an early-stage development scaffold. It must **not** be
>   used with real patient information.
> - No compliance claims are made for this software.

## Current status

The project foundation is in place: a Vite + React + Tailwind CSS frontend
with a branded landing screen, and a FastAPI backend with environment-based
configuration, explicit CORS, a welcome endpoint, a health endpoint, and
basic automated tests on both sides.

**Planned and not currently implemented:** Supabase authentication, Daily.co
video visits, PostgreSQL persistence, appointment booking, patient records,
and SOAP notes.

## Tech stack

| Layer    | Technology                                  |
|----------|---------------------------------------------|
| Frontend | React 19, Vite 8, Tailwind CSS 4, Vitest 4  |
| Backend  | FastAPI, Uvicorn, pydantic-settings, pytest |

Verified with the actual toolchain used in the development environment:
Node v22.22.2, npm 10.9.7, Python 3.11.15, pip 24.0.

## Local development

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt   # includes runtime requirements.txt
cp .env.example .env                  # adjust FRONTEND_ORIGINS if needed
uvicorn app.main:app --reload         # serves on http://localhost:8000
```

- `GET /` — welcome message
- `GET /health` — health check (`{"status": "ok"}`)

Run backend tests from the `backend/` directory:

```bash
python -m pytest tests
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env                  # adjust VITE_API_BASE_URL if needed
npm run dev                           # serves on http://localhost:5173
```

Other frontend commands:

```bash
npm test          # run Vitest unit tests
npm run build     # production build into frontend/dist/
npm run preview   # serve the production build locally
```

## Configuration

Both apps read configuration from a local `.env` file (never committed);
sanitized templates are provided as `.env.example`.

- **Backend** — `FRONTEND_ORIGINS`: comma-separated list of allowed CORS
  origins, e.g. `http://localhost:5173,https://app.example.com`.
- **Frontend** — `VITE_API_BASE_URL`: base URL of the backend API.
