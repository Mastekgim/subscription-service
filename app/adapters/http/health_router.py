from fastapi import APIRouter, Depends, HTTPException
from app.infrastructure.db import get_db

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
async def health():
    """Базовая проверка работоспособности сервиса"""
    return {"status": "ok", "service": "subscription-service"}

@router.get("/db")
async def health_db(db=Depends(get_db)):
    """Проверка подключения к MongoDB"""
    try:
        # Пытаемся выполнить ping к базе данных
        await db.command("ping")
        return {
            "status": "ok",
            "message": "Database connection successful",
            "database": db.name
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Database connection failed: {str(e)}"
        )