from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Notification(BaseModel):
    notification_id: int
    user_id: int
    order_id: Optional[int] = None
    type: str  # "order_placed", "payment_success", "order_shipped", "order_delivered"
    message: str
    is_read: Optional[bool] = False
    created_at: Optional[datetime] = None
