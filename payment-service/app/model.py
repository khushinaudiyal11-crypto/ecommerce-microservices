from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Payment(BaseModel):
    payment_id: int
    order_id: int
    user_id: int
    amount: float
    payment_method: str  # "card", "upi", "netbanking"
    status: Optional[str] = "pending"
    created_at: Optional[datetime] = None