# app/infrastructure/mongo_subscription_repo.py
from datetime import datetime
from typing import List, Optional
from app.domain.subscription import Subscription
from app.domain.repositories import SubscriptionRepository


class MongoSubscriptionRepository(SubscriptionRepository):


    def __init__(self, db):
        self.collection = db["subscriptions"]

    async def create(self, sub: Subscription) -> Subscription:
        data = sub.dict(exclude_none=True)
        result = await self.collection.insert_one(data)
        sub.id = str(result.inserted_id)
        return sub

    async def find_by_user(self, user_id: str) -> Optional[Subscription]:
        doc = await self.collection.find_one({"user_id": user_id})

        if not doc:
            return None

        return self._doc_to_subscription(doc)

    async def find_all(self) -> List[Subscription]:
        cursor = self.collection.find({})
        docs = await cursor.to_list(length=None)

        return [self._doc_to_subscription(doc) for doc in docs]

    async def update(self, user_id: str, sub: Subscription) -> Subscription:
        update_data = {
            "plan_type": sub.plan_type,
            "start_date": sub.start_date,
            "end_date": sub.end_date,
            "payment_status": sub.payment_status
        }

        result = await self.collection.update_one(
            {"user_id": user_id},
            {"$set": update_data}
        )

        if result.matched_count == 0:
            raise ValueError(f"Subscription for user {user_id} not found")

        return await self.find_by_user(user_id)

    async def delete(self, user_id: str) -> None:
        result = await self.collection.delete_one({"user_id": user_id})

        if result.deleted_count == 0:
            raise ValueError(f"Subscription for user {user_id} not found")

    async def cancel(self, user_id: str) -> None:
        result = await self.collection.update_one(
            {"user_id": user_id},
            {"$set": {"payment_status": "cancelled"}}
        )

        if result.matched_count == 0:
            raise ValueError(f"Subscription for user {user_id} not found")

    def _doc_to_subscription(self, doc: dict) -> Subscription:

        start_date = doc.get("start_date")
        end_date = doc.get("end_date")

        # Преобразуем даты в datetime, если нужно
        if start_date and isinstance(start_date, str):
            start_date = datetime.fromisoformat(start_date)
        if end_date and isinstance(end_date, str):
            end_date = datetime.fromisoformat(end_date)

        return Subscription(
            id=str(doc.get("_id")),
            user_id=doc.get("user_id"),
            plan_type=doc.get("plan_type", "unknown"),
            start_date=start_date,
            end_date=end_date,
            payment_status=doc.get("payment_status", "unknown")
        )