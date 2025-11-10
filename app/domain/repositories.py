# app/domain/repositories.py
from typing import List, Optional
from app.domain.entities import Subscription, Booking


class SubscriptionRepository:


    async def create(self, sub: Subscription) -> Subscription:
        """Создать новую подписку"""
        raise NotImplementedError

    async def find_by_user(self, user_id: str) -> Optional[Subscription]:
        """Найти подписку по ID пользователя"""
        raise NotImplementedError

    async def find_all(self) -> List[Subscription]:
        """Получить все подписки"""
        raise NotImplementedError

    async def update(self, user_id: str, sub: Subscription) -> Subscription:
        """Обновить подписку пользователя"""
        raise NotImplementedError

    async def delete(self, user_id: str) -> None:
        """Удалить подписку пользователя (физическое удаление)"""
        raise NotImplementedError

    async def cancel(self, user_id: str) -> None:
        """Отменить подписку (логическое удаление - изменение статуса)"""
        raise NotImplementedError


class BookingRepository:


    async def create(self, booking: Booking) -> Booking:

        raise NotImplementedError

    async def list_user_bookings(self, user_id: str) -> List[Booking]:

        raise NotImplementedError