from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Tracking(BaseModel):
    tracking_id: int
    order_id: int
    status: Optional[str] = "order placed"
    location: Optional[str] = "Warehouse"
    updated_at: Optional[datetime] = None