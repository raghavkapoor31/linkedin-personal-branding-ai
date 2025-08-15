# LinkedIn Personal Branding AI Agent

An autonomous AI agent that researches, creates, schedules, and posts LinkedIn content for personal branding. It analyzes user context, researches trends, plans a content calendar, generates multi-format posts, optimizes engagement, and tracks performance.

## Tech Stack
- Backend: FastAPI (Python), LangChain-style orchestration, APScheduler
- AI/LLM: OpenAI GPT-4/4o (configurable)
- Integrations: LinkedIn API (OAuth 2.0)
- DB: SQLite (dev) / PostgreSQL (prod), SQLAlchemy ORM
- Cache/Queue: Redis (optional)
- Frontend: Next.js (React, TypeScript)
- Deployment: Docker, docker-compose (AWS/GCP/Azure ready)

## Features (MVP)
- User profile & brand preferences storage
- Industry research via NewsAPI/RSS (pluggable)
- Intelligent content generation with brand voice
- Hashtag suggestions & engagement optimization
- Content calendar with scheduling & automated posting
- Basic analytics and A/B variants

## Quick Start (Local)
1) Prerequisites
- Docker and Docker Compose installed
- Create a LinkedIn Developer App and get `LINKEDIN_CLIENT_ID` and `LINKEDIN_CLIENT_SECRET`
- Optional: NewsAPI key for trend research
- OpenAI API key

2) Configure environment
Copy and fill the environment template:
```bash
cp .env.example .env
```

3) Start services
```bash
docker compose up --build
```
- Backend: http://localhost:8000 (docs at `/docs`)
- Frontend: http://localhost:3000

4) Connect LinkedIn
- Open the frontend → Settings → “Connect LinkedIn” to complete OAuth

## Development Without Docker
Backend:
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Environment Variables
See `.env.example` for all variables. Key ones:
- `OPENAI_API_KEY`
- `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`, `LINKEDIN_REDIRECT_URI`
- `DATABASE_URL` (defaults to SQLite for dev)
- `NEWSAPI_API_KEY` (optional)
- `APP_SECRET_KEY`

## High-Level Architecture
- FastAPI hosts:
  - OAuth routes for LinkedIn
  - Content generation and scheduling endpoints
  - Analytics endpoints and calendar
  - Background scheduler for auto-posting
- Services:
  - `linkedin.py` for LinkedIn API operations
  - `openai_client.py` for LLM prompts
  - `research.py` for trend/topic gathering
  - `scheduler.py` using APScheduler
- Agent:
  - `content_agent.py` orchestrates research → strategy → generation → optimization

## Security Notes
- Store secrets only in env vars or secret managers in production
- Use HTTPS and a proper reverse proxy in production

## Deploying to Cloud (Outline)
- Build images and push to registry
- Provision Postgres and Redis
- Configure environment (secrets)
- Run containers behind HTTPS ingress (e.g., Nginx/ALB/Cloud Run/AKS/EKS/GKE)

## License
MIT
