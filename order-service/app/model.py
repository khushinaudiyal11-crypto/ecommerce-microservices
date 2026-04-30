from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class Order(BaseModel):
    order_id: int
    user_id: int
    product_id: int
    quantity: int = Field(..., gt=0)

    total_price: Optional[float] = None
    status: Optional[str] = "created"
    created_at: Optional[datetime] = None