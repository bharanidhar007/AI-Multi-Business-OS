# AI Business OS - MVP (Full-stack starter)
This repository is a scaffolded MVP for a multi-tenant AI Business OS SaaS.
It includes a Next.js frontend placeholder, FastAPI backend with basic multi-tenant middleware,
auth (JWT), RBAC skeleton, database models, Docker Compose for local dev, and integration placeholders for:
- OpenAI (GPT & Whisper)
- ElevenLabs / Azure TTS
- Twilio (Voice/SMS)
- Stripe (subscriptions)
- QuickBooks/Xero (placeholders)

## What's included
- /frontend - Next.js app (starter)
- /backend - FastAPI app with tenant-aware dependency, auth, and example endpoints
- docker-compose.yml - local dev environment (Postgres + Redis + backend + frontend)
- docs/AI-Business-OS-Guide.docx - a Word guide with usage & next steps

## Quickstart (local)
1. Install Docker & Docker Compose.
2. Copy `.env.example` -> `.env` and update secrets.
3. `docker compose up --build`
4. Backend: http://localhost:8000
5. Frontend: http://localhost:3000

## Notes
This is an MVP scaffold. Replace API keys and implement production-grade security, logging, and scaling.
