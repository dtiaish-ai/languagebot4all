from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes import auth, users, lessons, progress

app = FastAPI(
    title="language4all API",
    description="Backend API for the language4all learning platform",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ─── CORS ───────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Routers ────────────────────────────────────────────────────────────────────
app.include_router(auth.router,     prefix="/api/v1/auth",     tags=["Auth"])
app.include_router(users.router,    prefix="/api/v1/users",    tags=["Users"])
app.include_router(lessons.router,  prefix="/api/v1/lessons",  tags=["Lessons"])
app.include_router(progress.router, prefix="/api/v1/progress", tags=["Progress"])


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": "language4all-api"}
