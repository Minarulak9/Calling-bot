from fastapi import FastAPI
from app.config import settings
from app.twilio_handlers import router as twilio_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="AI Calling Bot MVP",
        version="0.1.0",
    )

    # Health check
    @app.get("/health")
    async def health():
        return {
            "status": "ok",
            "env": settings.ENV
        }

    # Twilio webhooks
    app.include_router(twilio_router, prefix="/voice")

    return app

app = create_app()
