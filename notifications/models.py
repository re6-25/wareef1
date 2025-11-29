from django.db import models
from django.conf import settings
from projects.models import Project
class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ("project", "مشروع"),
        ("system", "نظام"),
        ("custom", "مخصص"),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications"
    )
    message = models.TextField()
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="project_notifications"
    )
    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES,
        default="custom"
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "إشعار"
        verbose_name_plural = "الإشعارات"
    def __str__(self):
        return f"{self.user} - {self.message[:20]}"
    def mark_as_read(self):
        self.is_read = True
        self.save(update_fields=["is_read"])
