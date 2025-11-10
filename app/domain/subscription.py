# app/domain/subscription.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Subscription(BaseModel):
    id: Optional[str]  # MongoDB ObjectId
    user_id: str
    plan_type: str
    start_date: datetime
    end_date: datetime
    payment_status: str
