from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class Subscription(BaseModel):
    id: Optional[str]
    user_id: str
    plan_type: str
    start_date: datetime
    end_date: datetime
    payment_status: str  # 'paid' | 'pending' | 'failed'

class Booking(BaseModel):
    id: Optional[str]
    user_id: str
    lesson_id: str
    schedule_time: datetime
    status: str  # 'reserved' | 'cancelled'
