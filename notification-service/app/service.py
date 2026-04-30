from datetime import datetime

notifications = []

def create_notification(notification):
    notif_dict = notification.dict()
    notif_dict["is_read"] = False
    notif_dict["created_at"] = datetime.utcnow().isoformat()
    notifications.append(notif_dict)
    return notif_dict

def get_all_notifications():
    return notifications

def get_notifications_by_user(user_id: int):
    return [n for n in notifications if n["user_id"] == user_id]

def get_notification_by_id(notification_id: int):
    for n in notifications:
        if n["notification_id"] == notification_id:
            return n
    return None

def mark_as_read(notification_id: int):
    for n in notifications:
        if n["notification_id"] == notification_id:
            n["is_read"] = True
            return n
    return None

def mark_all_read_for_user(user_id: int):
    updated = []
    for n in notifications:
        if n["user_id"] == user_id:
            n["is_read"] = True
            updated.append(n)
    return updated

def delete_notification(notification_id: int):
    for i, n in enumerate(notifications):
        if n["notification_id"] == notification_id:
            return notifications.pop(i)
    return None
