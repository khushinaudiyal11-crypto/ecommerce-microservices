from fastapi import APIRouter
from app.model import Order
from app.service import create_order, get_orders

router = APIRouter()

@router.post("/orders")
def create(order: Order):
    return create_order(order)

@router.get("/orders")
def read():
    return get_orders()