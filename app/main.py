from fastapi import FastAPI
from app.adapters.http.subscription_router import router as subscription_router
from app.adapters.http.health_router import router as health_router


def create_app():
    app = FastAPI(
        title="Subscription Service",
        description="Clean Architecture Subscription Microservice",
        version="1.0.0"
    )

    # Подключаем роутеры
    app.include_router(subscription_router)
    app.include_router(health_router)

    @app.get("/")
    async def root():
        return {
            "message": "Subscription Service API",
            "docs": "/docs",
            "health": "/health",
            "health_db": "/health/db"
        }

    return app


app = create_app()