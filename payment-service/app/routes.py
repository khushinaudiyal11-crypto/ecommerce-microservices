from fastapi import APIRouter, HTTPException
from app.model import Payment
from app import service

router = APIRouter()

@router.post("/payments")
def create_payment(payment: Payment):
    return service.create_payment(payment)

@router.get("/payments")
def get_payments():
    return service.get_payments()

@router.get("/payments/order/{order_id}")
def get_payment_by_order(order_id: int):
    payment = service.get_payment_by_order(order_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment