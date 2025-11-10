# app/usecase/subscription_service.py
from datetime import datetime, timedelta
from app.domain.subscription import Subscription
from app.domain.repositories import SubscriptionRepository
from typing import Optional


class SubscriptionService:
    """
    Use Case Layer - бизнес-логика для управления подписками
    Соблюдаем Dependency Rule: зависим только от интерфейсов
    """

    def __init__(self, repo: SubscriptionRepository):
        self.repo = repo

    async def activate(self, user_id: str, plan_type: str):
        """
        Активирует новую подписку для пользователя
        """
        # Бизнес-правило: определяем длительность по типу плана
        duration_days = self._get_plan_duration(plan_type)

        start_date = datetime.utcnow()
        end_date = start_date + timedelta(days=duration_days)

        sub = Subscription(
            id=None,
            user_id=user_id,
            plan_type=plan_type,
            start_date=start_date,
            end_date=end_date,
            payment_status="paid"
        )

        created = await self.repo.create(sub)
        return {
            "message": "Subscription activated",
            "subscription": created.dict()
        }

    async def get_status(self, user_id: str):
        """
        Получает текущий статус подписки пользователя
        """
        sub = await self.repo.find_by_user(user_id)

        if not sub:
            return None

        # Бизнес-правило: проверяем, активна ли подписка
        is_active = (
                sub.payment_status == "paid" and
                sub.end_date > datetime.utcnow()
        )

        return {
            "user_id": sub.user_id,
            "plan_type": sub.plan_type,
            "is_active": is_active,
            "start_date": sub.start_date.isoformat(),
            "end_date": sub.end_date.isoformat(),
            "payment_status": sub.payment_status
        }

    async def get_all(self):
        """
        Получает все подписки (для администратора)
        """
        subscriptions = await self.repo.find_all()
        return {
            "count": len(subscriptions),
            "subscriptions": [sub.dict() for sub in subscriptions]
        }

    async def update(
            self,
            user_id: str,
            plan_type: Optional[str] = None,
            payment_status: Optional[str] = None,
            end_date: Optional[datetime] = None
    ):
        """
        Полное обновление подписки (PUT)
        """
        existing = await self.repo.find_by_user(user_id)

        if not existing:
            raise ValueError(f"Subscription for user {user_id} not found")

        # Обновляем все поля
        if plan_type:
            existing.plan_type = plan_type
        if payment_status:
            existing.payment_status = payment_status
        if end_date:
            existing.end_date = end_date

        updated = await self.repo.update(user_id, existing)

        return {
            "message": "Subscription updated successfully",
            "subscription": updated.dict()
        }

    async def partial_update(
            self,
            user_id: str,
            plan_type: Optional[str] = None,
            payment_status: Optional[str] = None
    ):
        """
        Частичное обновление подписки (PATCH)
        """
        existing = await self.repo.find_by_user(user_id)

        if not existing:
            raise ValueError(f"Subscription for user {user_id} not found")

        # Обновляем только указанные поля
        if plan_type:
            existing.plan_type = plan_type
            # Бизнес-правило: при смене плана пересчитываем дату окончания
            duration = self._get_plan_duration(plan_type)
            existing.end_date = datetime.utcnow() + timedelta(days=duration)

        if payment_status:
            existing.payment_status = payment_status

        updated = await self.repo.update(user_id, existing)

        return {
            "message": "Subscription partially updated",
            "subscription": updated.dict()
        }

    async def delete(self, user_id: str):
        """
        Удаляет подписку пользователя (физическое удаление)
        """
        existing = await self.repo.find_by_user(user_id)

        if not existing:
            raise ValueError(f"Subscription for user {user_id} not found")

        await self.repo.delete(user_id)

        return {
            "message": f"Subscription for user {user_id} deleted successfully"
        }

    async def cancel(self, user_id: str):
        """
        Отменяет подписку (логическое удаление - меняет статус)
        """
        existing = await self.repo.find_by_user(user_id)

        if not existing:
            raise ValueError(f"Subscription for user {user_id} not found")

        await self.repo.cancel(user_id)

        return {
            "message": "Subscription cancelled",
            "user_id": user_id
        }

    def _get_plan_duration(self, plan_type: str) -> int:
        """
        Бизнес-правило: длительность подписки в зависимости от плана
        """
        durations = {
            "Basic": 30,  # 1 месяц
            "Standard": 90,  # 3 месяца
            "Premium": 365  # 1 год
        }
        return durations.get(plan_type, 30)