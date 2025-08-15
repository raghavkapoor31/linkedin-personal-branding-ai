# LinkedIn Personal Branding AI Agent (LPB)

An autonomous agent that researches trends, crafts brand‑consistent LinkedIn content, schedules posts, and tracks performance. Built with FastAPI and Next.js.

## 1. Executive Summary
- Purpose: Automate personal branding on LinkedIn (research → ideate → generate → schedule → analyze)
- Stack: FastAPI (Python), Next.js (React/TS), SQLite (dev) / Postgres (prod), APScheduler, optional OpenAI
- Status: Demo mode works offline (no LinkedIn keys). OAuth + auto-posting available when keys/Page are provided

## 2. Features
- Intelligent content generation with brand voice (LLM with local fallback)
- Trend research via NewsAPI or built-in fallback topics
- Content calendar (scheduling + auto-post background job)
- Basic analytics (counts + placeholders for engagement)
- Hashtag suggestions, multi-format (text/article/carousel – text implemented)
- OAuth shell for LinkedIn; posting via UGC API when configured

## 3. Architecture
- Frontend (`frontend/`): Next.js (App Router) with a simple design system in `app/globals.css`
  - Pages: `page.tsx` (home), `generate/page.tsx`, `calendar/page.tsx`, `analytics/page.tsx`
  - Proxy rewrites `/backend/* → http://127.0.0.1:8000/*` to avoid CORS
- Backend (`backend/`): FastAPI
  - `app/main.py`: app init, CORS, routers, startup (scheduler)
  - `app/models.py`: SQLAlchemy models (`User`, `LinkedInToken`, `ContentItem`, `ScheduledPost`, `PostPerformance`)
  - `app/schemas.py`: Pydantic request/response models
  - Routers: `auth.py`, `content.py`, `analytics.py`, `calendar.py`
  - Services: `openai_client.py`, `research.py`, `linkedin.py`, `scheduler.py`
  - DB: `app/db.py` (engine/session), SQLite by default
- Agent (`app/agent/content_agent.py`): orchestrates research → LLM generation → hashtagging
- Scheduler: APScheduler job runs every 60s to post due content via LinkedIn UGC API

### 3.1 Sequence (Generate → Schedule → Post)
1) User calls POST `/api/content/generate` → content saved in DB
2) User schedules via POST `/api/content/{id}/schedule` → creates `ScheduledPost`
3) Scheduler picks due items → `linkedin.post_text_update` → status updated to `posted|failed`

## 4. Data Model (summary)
- `User`: id, email, name, linkedin_member_urn, brand_voice, interests
- `LinkedInToken`: access_token, refresh_token, expires_at (per user)
- `ContentItem`: title, body, format, hashtags, language, created_at
- `ScheduledPost`: content_id, scheduled_for, status, platform_post_id
- `PostPerformance`: likes, comments, shares, impressions, sentiment_score

## 5. API Reference (key endpoints)
- Health: GET `/health`
- Auth:
  - GET `/api/auth/linkedin/login` (redirect) | `?redirect=false` returns `{ auth_url }`
  - GET `/api/auth/linkedin/callback?code=…`
- Content:
  - POST `/api/content/generate` { user_id, topic?, format, language } → `ContentItem`
  - POST `/api/content/{content_id}/schedule` { scheduled_for: ISO8601 UTC }
  - POST `/api/content/{content_id}/post-now` (schedule immediate)
- Calendar:
  - GET `/api/calendar/scheduled` → list of `ScheduledPost`
- Analytics:
  - GET `/api/analytics/summary` → aggregate metrics

## 6. Environment & Config
Create `.env` (see `.env.example`):
```
OPENAI_API_KEY=
APP_SECRET_KEY=change_me_secure
LINKEDIN_CLIENT_ID=
LINKEDIN_CLIENT_SECRET=
LINKEDIN_REDIRECT_URI=http://localhost:8000/api/auth/linkedin/callback
DATABASE_URL=sqlite:///./app.db
NEWSAPI_API_KEY=
BACKEND_CORS_ORIGINS=http://localhost:3000
SCHEDULER_TZ=UTC
```

## 7. Local Development
Backend:
```
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
Frontend:
```
cd frontend
npm install
npm run dev
```
- Frontend dev server: http://localhost:3000
- Backend: http://127.0.0.1:8000 (docs at `/docs`)

## 8. Demo Mode (no LinkedIn)
- Generate content at `/generate`
- Use “Schedule in 5 min” and view `/calendar`
- Check `/analytics`
- “Copy body” to publish manually on LinkedIn

## 9. LinkedIn Integration (when you have a Page)
1) Create Developer App at `linkedin.com/developers/apps` under your Company Page
2) Products: Sign In with LinkedIn, Share on LinkedIn
3) OAuth Redirect: `http://localhost:8000/api/auth/linkedin/callback`
4) Scopes: `r_liteprofile r_emailaddress w_member_social`
5) Put keys in `.env` and restart backend
6) Click “Connect LinkedIn” (home page) → complete OAuth

Notes:
- LinkedIn requires a Company Page and Admin role
- Posting to personal profiles via API is not supported for this use case

## 10. Assignment Constraint: No Business Page as a Normal User (Deep Dive)
When you are a normal user (student/individual) without a Company Page, LinkedIn’s platform policy prevents you from enabling auto‑posting via the API. Key points:
- API requirement: The standard, supported route to publish via API is through a LinkedIn Company Page using the “Share on LinkedIn” product and the `w_member_social` scope.
- Admin requirement: Your LinkedIn Developer App must be associated with a Company Page, and your account must be an Admin of that Page to post on its behalf.
- Page creation limits: New or low‑trust accounts are often blocked from creating a Page. LinkedIn checks signals like connections, profile completeness, and account age. The UI shows “You don’t have enough connections to create a Page.”
- Personal profile posting: Posting directly to personal profiles via API is restricted/unsupported for most apps and not viable for assignment timelines.

Practical options for an assignment:
- Demo Mode (recommended): Show complete product flow without API posting.
  - Research → Generate → Schedule (visible in Calendar) → Analytics.
  - Use the “Copy body” action to publish manually on linkedin.com.
- Borrow a Page temporarily: Get added as Admin to any existing organization/club Page.
  - Create the Developer App under that Page, configure OAuth/scopes, add keys to `.env`, restart, and auto‑posting will work.
- Prepare for future eligibility: Grow your account (10–20 real connections), verify email/phone, complete profile. Retry Page creation after 24–72 hours.

How to present this constraint in your report:
- “Due to LinkedIn’s Page Admin requirement and Page creation limits for new accounts, the live auto‑posting portion is disabled in demo mode. All other components (research, generation, scheduling, analytics) are fully implemented and demonstrable. The OAuth/posting path is wired and can be switched on immediately once Page admin access is available.”

## 11. Security & Compliance
- Store secrets only in environment variables or a secret manager
- Use HTTPS + reverse proxy in production
- Do not log tokens; rotate on breach; restrict scopes

## 12. Deployment (overview)
- Containers: Dockerfiles for backend & frontend; `docker-compose.yml`
- Cloud: provision Postgres & Redis (optional); configure secrets; deploy behind HTTPS (ALB/NGINX/Cloud Run)

## 13. Extensibility Roadmap
- A/B testing variants and winner selection
- Sentiment analysis and audience clustering
- Carousel/image generation with asset uploads
- Competitor analysis (page scraping + embeddings)
- Multi-language post generation with translation QA
- Webhooks/cron to fetch engagement metrics

## 14. Troubleshooting
- “Failed to fetch” from frontend: use `/backend/…` proxy rewrites (already configured)
- 500 “LinkedIn OAuth not configured”: set `LINKEDIN_*` vars and restart backend
- 403 on posting: ensure `w_member_social` and Page Admin role
- “redirect_uri mismatch”: LinkedIn app must match exactly

## 15. License
MIT

---
Generated: {date}
