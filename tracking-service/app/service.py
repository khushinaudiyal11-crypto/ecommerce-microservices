import requests
from datetime import datetime

tracking_db = []
NOTIFICATION_SERVICE = "http://127.0.0.1:8006"

def send_notification(user_id, order_id, notif_type, message):
    try:
        requests.post(f"{NOTIFICATION_SERVICE}/notifications", json={
            "notification_id": int(datetime.utcnow().timestamp() * 1000) % 2147483647,
            "user_id": user_id,
            "order_id": order_id,
            "type": notif_type,
            "message": message
        }, timeout=2)
    except Exception:
        pass  # don't block tracking if notification service is down

def create_tracking(tracking):
    tracking_dict = tracking.dict()
    tracking_dict["updated_at"] = datetime.utcnow().isoformat()
    tracking_db.append(tracking_dict)

    # Send notification based on status
    status = tracking.status or "Order Placed"
    notif_type = "order_shipped" if "ship" in status.lower() else "order_delivered" if "deliver" in status.lower() else "order_placed"
    send_notification(
        user_id=tracking.tracking_id,  # use tracking_id as proxy; ideally pass user_id
        order_id=tracking.order_id,
        notif_type=notif_type,
        message=f"Your order #{tracking.order_id} status updated: {status} — {tracking.location or 'In transit'}"
    )

    return tracking_dict

def get_tracking_by_order(order_id: int):
    for t in tracking_db:
        if t["order_id"] == order_id:
            return t
    return None

def get_all_tracking():
    return tracking_db