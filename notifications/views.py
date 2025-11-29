from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Notification
@login_required
def notification_list(request):
    notifications = (
        request.user.notifications
        .select_related("project")
        .order_by("-created_at")
    )
    return render(request, "notifications/notification_list.html", {
        "notifications": notifications
    })
@login_required
def mark_as_read(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save(update_fields=["is_read"])
    return redirect("notifications:notification_list")
@login_required
def mark_all_as_read(request):
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect("notifications:notification_list")
