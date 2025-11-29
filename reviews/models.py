from django.db import models
from django.conf import settings
from projects.models import Project
class Review(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="المشروع"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="user_reviews",
        verbose_name="المستخدم"
    )
    rating = models.PositiveSmallIntegerField(default=1, verbose_name="التقييم")
    comment = models.TextField(blank=True, verbose_name="التعليق")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإضافة")
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "مراجعة"
        verbose_name_plural = "مراجعات"
    def __str__(self):
        return f"{self.user} - {self.project} ({self.rating})"
