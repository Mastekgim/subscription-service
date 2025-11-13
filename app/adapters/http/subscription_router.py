# app/adapters/http/subscription_router.py

from fastapi import APIRouter, Depends, HTTPException, status
from app.usecase.subscription_service import SubscriptionService
from app.infrastructure.mongo_subscription_repo import MongoSubscriptionRepository
from app.infrastructure.db import get_db
from app.schemas import ActivateSubscriptionRequest, UpdateSubscriptionRequest
from typing import Optional
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.post("/activate", status_code=status.HTTP_201_CREATED)
async def activate(request: ActivateSubscriptionRequest, db=Depends(get_db)):
    """
    Активирует подписку для пользователя
    """
    try:
        logger.info(f"Activating subscription for user: {request.user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))
        result = await service.activate(request.user_id, request.plan_type.value)
        logger.info(f"Subscription activated successfully for user: {request.user_id}")
        return result
    except Exception as e:
        logger.error(f"Error activating subscription: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to activate subscription: {str(e)}"
        )


@router.get("/status")
async def get_status(user_id: str, db=Depends(get_db)):
    """
    Возвращает статус подписки пользователя
    """
    try:
        logger.info(f"Getting subscription status for user: {user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))
        subscription = await service.get_status(user_id)

        if not subscription:
            logger.warning(f"Subscription not found for user: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Subscription for user '{user_id}' not found. Please activate a subscription first."
            )

        logger.info(f"Subscription status retrieved for user: {user_id}")
        return subscription
    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        logger.error(f"Error getting subscription status: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve subscription status: {str(e)}"
        )


@router.get("/all")
async def get_all_subscriptions(db=Depends(get_db)):
    """
    Возвращает все подписки (для администратора)
    """
    try:
        logger.info("Getting all subscriptions")
        service = SubscriptionService(MongoSubscriptionRepository(db))
        result = await service.get_all()
        logger.info(f"Retrieved {result.get('count', 0)} subscriptions")
        return result
    except Exception as e:
        logger.error(f"Error getting all subscriptions: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve subscriptions: {str(e)}"
        )


@router.put("/{user_id}", status_code=status.HTTP_200_OK)
async def update_subscription(
        user_id: str,
        request: UpdateSubscriptionRequest,
        db=Depends(get_db)
):
    """
    Полное обновление подписки пользователя
    """
    try:
        logger.info(f"Updating subscription for user: {user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))

        updated = await service.update(
            user_id=user_id,
            plan_type=request.plan_type.value if request.plan_type else None,
            payment_status=request.payment_status,
            end_date=request.end_date
        )

        logger.info(f"Subscription updated successfully for user: {user_id}")
        return updated
    except ValueError as e:
        logger.warning(f"Subscription not found for update: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error updating subscription: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update subscription: {str(e)}"
        )


@router.patch("/{user_id}", status_code=status.HTTP_200_OK)
async def partial_update_subscription(
        user_id: str,
        plan_type: Optional[str] = None,
        payment_status: Optional[str] = None,
        db=Depends(get_db)
):
    """
    Частичное обновление подписки
    """
    try:
        logger.info(f"Partially updating subscription for user: {user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))

        updated = await service.partial_update(
            user_id=user_id,
            plan_type=plan_type,
            payment_status=payment_status
        )

        logger.info(f"Subscription partially updated for user: {user_id}")
        return updated
    except ValueError as e:
        logger.warning(f"Subscription not found for partial update: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error partially updating subscription: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to partially update subscription: {str(e)}"
        )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subscription(user_id: str, db=Depends(get_db)):
    """
    Удаляет подписку пользователя
    """
    try:
        logger.info(f"Deleting subscription for user: {user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))
        await service.delete(user_id)
        logger.info(f"Subscription deleted successfully for user: {user_id}")
        return None
    except ValueError as e:
        logger.warning(f"Subscription not found for deletion: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error deleting subscription: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete subscription: {str(e)}"
        )


@router.post("/cancel", status_code=status.HTTP_200_OK)
async def cancel(user_id: str, db=Depends(get_db)):
    """
    Отменяет активную подписку пользователя
    """
    try:
        logger.info(f"Cancelling subscription for user: {user_id}")
        service = SubscriptionService(MongoSubscriptionRepository(db))
        result = await service.cancel(user_id)
        logger.info(f"Subscription cancelled successfully for user: {user_id}")
        return result
    except ValueError as e:
        logger.warning(f"Subscription not found for cancellation: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error cancelling subscription: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to cancel subscription: {str(e)}"
        )