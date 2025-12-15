"""Application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.infrastructure.persistence.database import init_db
from app.presentation.http.routers import users, milestones, labels, issues, health
from app.setup.config.settings import settings


app = FastAPI(title="Issue Tracker API", version="1.0.0", debug=settings.debug)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router)
app.include_router(milestones.router)
app.include_router(labels.router)
app.include_router(issues.router)
app.include_router(health.router)


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    await init_db()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.host, port=settings.port)
