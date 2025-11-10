# app/adapters/http/subscription_router.py
from fastapi import APIRouter, Depends, HTTPException, status
from app.usecase.subscription_service import SubscriptionService
from app.infrastructure.mongo_subscription_repo import MongoSubscriptionRepository
from app.infrastructure.db import get_db
from app.schemas import ActivateSubscriptionRequest, UpdateSubscriptionRequest
from typing import Optional

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.post("/activate", status_code=status.HTTP_201_CREATED)
async def activate(request: ActivateSubscriptionRequest, db=Depends(get_db)):
    """
    Активирует подписку для пользователя с определённым планом (Basic, Standard, Premium)
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))
    return await service.activate(request.user_id, request.plan_type.value)


@router.get("/status")
async def get_status(user_id: str, db=Depends(get_db)):
    """
    Возвращает статус текущей подписки пользователя
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))
    subscription = await service.get_status(user_id)

    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Subscription for user {user_id} not found"
        )

    return subscription


@router.get("/all")
async def get_all_subscriptions(db=Depends(get_db)):
    """
    Возвращает все подписки (для администратора)
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))
    return await service.get_all()


@router.put("/{user_id}", status_code=status.HTTP_200_OK)
async def update_subscription(
        user_id: str,
        request: UpdateSubscriptionRequest,
        db=Depends(get_db)
):
    """
    Полное обновление подписки пользователя
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))

    try:
        updated = await service.update(
            user_id=user_id,
            plan_type=request.plan_type.value if request.plan_type else None,
            payment_status=request.payment_status,
            end_date=request.end_date
        )
        return updated
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.patch("/{user_id}", status_code=status.HTTP_200_OK)
async def partial_update_subscription(
        user_id: str,
        plan_type: Optional[str] = None,
        payment_status: Optional[str] = None,
        db=Depends(get_db)
):
    """
    Частичное обновление подписки пользователя
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))

    try:
        updated = await service.partial_update(
            user_id=user_id,
            plan_type=plan_type,
            payment_status=payment_status
        )
        return updated
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subscription(user_id: str, db=Depends(get_db)):
    """
    Удаляет подписку пользователя
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))

    try:
        await service.delete(user_id)
        return None
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post("/cancel", status_code=status.HTTP_200_OK)
async def cancel(user_id: str, db=Depends(get_db)):
    """
    Отменяет активную подписку пользователя
    """
    service = SubscriptionService(MongoSubscriptionRepository(db))

    try:
        result = await service.cancel(user_id)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )