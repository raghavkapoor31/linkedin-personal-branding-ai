from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .db import Base, engine
from .services.scheduler import scheduler
from .routers import auth, content, analytics, calendar

app = FastAPI(title="LinkedIn Personal Branding AI Agent", version="0.1.0")

# CORS
origins_env = (settings.backend_cors_origins or "").strip()
if not origins_env or origins_env == "*":
    allow_origins = ["*"]
    allow_credentials = False
else:
    allow_origins = [o.strip() for o in origins_env.split(",") if o.strip()]
    allow_credentials = True

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"]) 
app.include_router(content.router, prefix="/api/content", tags=["content"]) 
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics"]) 
app.include_router(calendar.router, prefix="/api/calendar", tags=["calendar"]) 


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    if not scheduler.running:
        scheduler.start()


@app.get("/")
def root():
    return {"ok": True, "service": app.title, "version": app.version}


@app.get("/health")
def health():
    return {"status": "healthy"}
