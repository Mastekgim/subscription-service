# app/adapters/http/health_router.py
from fastapi import APIRouter, Depends, HTTPException, status
from app.infrastructure.db import get_db
import logging

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
async def health():
    """
    Базовая проверка работоспособности сервиса
    """
    logger.info("Health check endpoint called")
    return {
        "status": "ok",
        "service": "subscription-service",
        "version": "1.0.0",
        "message": "Service is running"
    }


@router.get("/db")
async def health_db(db=Depends(get_db)):
    """
    Проверка подключения к MongoDB Atlas
    Этот endpoint ОБЯЗАТЕЛЕН для Assignment 4!
    """
    try:
        logger.info("Database health check started")

        # Пытаемся выполнить ping к базе данных
        await db.command("ping")

        logger.info("Database connection successful")
        return {
            "status": "ok",
            "message": "Database connection successful",
            "database": db.name,
            "type": "MongoDB Atlas"
        }
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed. Please check MongoDB Atlas connection string and network access settings. Error: {str(e)}"
        )