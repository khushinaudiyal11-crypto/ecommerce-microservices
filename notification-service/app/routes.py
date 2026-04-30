from fastapi import APIRouter, HTTPException
from app.model import Notification
from app import service

router = APIRouter()

# Send / create a notification
@router.post("/notifications")
def send_notification(notification: Notification):
    return service.create_notification(notification)

# Get all notifications
@router.get("/notifications")
def get_all():
    return service.get_all_notifications()

# Get notifications for a specific user
@router.get("/notifications/user/{user_id}")
def get_by_user(user_id: int):
    notifs = service.get_notifications_by_user(user_id)
    if not notifs:
        raise HTTPException(status_code=404, detail="No notifications found for this user")
    return notifs

# Get a single notification by ID
@router.get("/notifications/{notification_id}")
def get_by_id(notification_id: int):
    notif = service.get_notification_by_id(notification_id)
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    return notif

# Mark a single notification as read
@router.put("/notifications/{notification_id}/read")
def mark_read(notification_id: int):
    notif = service.mark_as_read(notification_id)
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    return notif

# Mark all notifications as read for a user
@router.put("/notifications/user/{user_id}/read-all")
def mark_all_read(user_id: int):
    updated = service.mark_all_read_for_user(user_id)
    if not updated:
        raise HTTPException(status_code=404, detail="No notifications found for this user")
    return {"message": f"Marked {len(updated)} notifications as read", "notifications": updated}

# Delete a notification
@router.delete("/notifications/{notification_id}")
def delete(notification_id: int):
    notif = service.delete_notification(notification_id)
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    return {"message": "Notification deleted", "notification": notif}
