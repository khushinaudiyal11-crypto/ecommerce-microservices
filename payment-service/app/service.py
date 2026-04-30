import requests
from datetime import datetime

payments = []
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
        pass  # don't block payment if notification service is down

def create_payment(payment):
    payment_dict = payment.dict()
    payment_dict["status"] = "success"
    payment_dict["created_at"] = datetime.utcnow().isoformat()
    payments.append(payment_dict)

    # Send notification
    send_notification(
        user_id=payment.user_id,
        order_id=payment.order_id,
        notif_type="payment_success",
        message=f"Payment of ₹{payment.amount:,.0f} received for order #{payment.order_id}. Thank you!"
    )

    return payment_dict

def get_payments():
    return payments

def get_payment_by_order(order_id: int):
    for p in payments:
        if p["order_id"] == order_id:
            return p
    return None