from django.contrib import admin
from .models import Notification
def mark_as_read(modeladmin, request, queryset):
    updated = queryset.update(is_read=True)
    modeladmin.message_user(request, f"{updated} إشعار تم تحديده كمقروء")
def mark_as_unread(modeladmin, request, queryset):
    updated = queryset.update(is_read=False)
    modeladmin.message_user(request, f"{updated} إشعار تم تحديده كغير مقروء")
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "short_message", "project", "notification_type", "is_read", "created_at")
    list_filter = ("is_read", "notification_type", "created_at")
    search_fields = ("message", "user__username", "user__full_name", "project__title")
    readonly_fields = ("created_at",)
    actions = [mark_as_read, mark_as_unread]
    ordering = ("-created_at",)
    def short_message(self, obj):
        return obj.message[:50] + ("..." if len(obj.message) > 50 else "")
    short_message.short_description = "الرسالة"
