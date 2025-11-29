from django.db import models
from django.conf import settings
from django.utils import timezone
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="التصنيف")
    class Meta:
        verbose_name = "تصنيف"
        verbose_name_plural = "تصنيفات"
        ordering = ["name"]
    def __str__(self):
        return self.name
class Project(models.Model):
    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"
    STATUS_CHOICES = (
        (STATUS_PENDING, "قيد المراجعة"),
        (STATUS_APPROVED, "مقبول"),
        (STATUS_REJECTED, "مرفوض"),
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="projects",
        verbose_name="صاحبة المشروع",
    )
    title = models.CharField(max_length=200, db_index=True, verbose_name="عنوان المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, verbose_name="التصنيف"
    )
    governorate = models.CharField(
        max_length=100, blank=True, null=True, db_index=True, verbose_name="المحافظة"
    )
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default=STATUS_PENDING, db_index=True
    )
    archived = models.BooleanField(default=False, db_index=True, verbose_name="مؤرشف")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="أنشئ في")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخر تحديث")
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="approved_projects",
        verbose_name="تمت الموافقة بواسطة",
    )
    approved_at = models.DateTimeField(null=True, blank=True, verbose_name="تاريخ الموافقة")
    class Meta:
        verbose_name = "مشروع"
        verbose_name_plural = "مشاريع"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["category", "status"]),
        ]
    def __str__(self):
        return self.title
    def mark_approved(self, user):
        self.status = self.STATUS_APPROVED
        self.approved_by = user
        self.approved_at = timezone.now()
        self.save(update_fields=["status", "approved_by", "approved_at"])
    def archive(self):
        if not self.archived:
            self.archived = True
            self.save(update_fields=["archived"])
    def unarchive(self):
        if self.archived:
            self.archived = False
            self.save(update_fields=["archived"])
def project_image_path(instance, filename):
    return f"projects/{instance.project_id}/{filename}"
class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="images", verbose_name="المشروع"
    )
    image = models.ImageField(upload_to=project_image_path, verbose_name="الصورة")
    class Meta:
        verbose_name = "صورة مشروع"
        verbose_name_plural = "صور المشاريع"
    def __str__(self):
        return f"صورة {self.id} - {self.project.title}"
