from fastapi import APIRouter, HTTPException
from app.model import Tracking
from app import service

router = APIRouter()

@router.post("/tracking")
def create_tracking(tracking: Tracking):
    return service.create_tracking(tracking)

@router.get("/tracking/order/{order_id}")
def get_tracking(order_id: int):
    tracking = service.get_tracking_by_order(order_id)
    if not tracking:
        raise HTTPException(status_code=404, detail="Tracking not found")
    return tracking

@router.get("/tracking")
def get_all():
    return service.get_all_tracking()