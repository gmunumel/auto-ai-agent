"""Main application entry point for the AI agent."""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from src.config import settings
from src.routers import agent


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(title=settings.PROJECT_NAME)
    app.include_router(
        agent.router, prefix=f"{settings.API_V1_STR}/agent", tags=["agent"]
    )
    app.mount("/screenshots", StaticFiles(directory="screenshots"), name="screenshots")
    return app


app = create_app()
