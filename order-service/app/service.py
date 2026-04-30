import requests
from datetime import datetime

orders = []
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
        pass  # don't block order if notification service is down

def create_order(order):
    # Check USER
    user_response = requests.get(f"http://127.0.0.1:8001/users/{order.user_id}")
    if user_response.status_code != 200:
        return {"error": "User not found"}

    # Check PRODUCT
    product_response = requests.get(f"http://127.0.0.1:8002/products/{order.product_id}")
    if product_response.status_code != 200:
        return {"error": "Product not found"}

    product = product_response.json()

    order_dict = order.dict()
    order_dict["total_price"] = product["price"] * order.quantity
    order_dict["status"] = "created"
    order_dict["created_at"] = datetime.utcnow().isoformat()

    orders.append(order_dict)

    # Send notification
    send_notification(
        user_id=order.user_id,
        order_id=order.order_id,
        notif_type="order_placed",
        message=f"Your order #{order.order_id} for {product['name']} has been placed successfully!"
    )

    return order_dict


def get_orders():
    return orders