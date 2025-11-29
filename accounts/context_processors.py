from .models import CustomUser
from notifications.models import Notification
def global_context(request):
    user_role = None
    user_full_name = None
    unread_notifications = 0
    if request.user.is_authenticated:
        user_role = getattr(request.user, "role", None)
        user_full_name = getattr(request.user, "full_name", request.user.username)
        unread_notifications = Notification.objects.filter(user=request.user, is_read=False).count()
    return {
        "app_name": "منصة وريف",
        "user_role": user_role,
        "user_full_name": user_full_name,
        "unread_notifications": unread_notifications,
    }
