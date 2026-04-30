from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# SQLAlchemy DB model
class ProductDB(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    category = Column(String)
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=func.now())

# Pydantic model for API input
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    category: str
    image_url: Optional[str] = None

# Pydantic model for API output
class ProductOut(BaseModel):
    id: int
    name: str
    description: str
    price: float
    stock: int
    category: str
    image_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True