# app/schemas.py
from pydantic import BaseModel
from app.domain.plan_type_enum import PlanType
from typing import Optional
from datetime import datetime


class ActivateSubscriptionRequest(BaseModel):
    user_id: str
    plan_type: PlanType


class UpdateSubscriptionRequest(BaseModel):

    plan_type: Optional[PlanType] = None
    payment_status: str  # 'paid' | 'pending' | 'failed' | 'cancelled'
    end_date: datetime


class PartialUpdateSubscriptionRequest(BaseModel):

    plan_type: Optional[PlanType] = None
    payment_status: Optional[str] = None