from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.core.exceptions import ValidationError
from django.conf import settings
import os
def validate_certificate_file(file):
    valid_ext = ['.pdf', '.jpg', '.jpeg', '.png']
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in valid_ext:
        raise ValidationError("امتداد الملف غير مسموح. (pdf, jpg, png)")
    max_size = 10 * 1024 * 1024
    if file.size > max_size:
        raise ValidationError("حجم الملف أكبر من 10MB.")
class CustomUserManager(BaseUserManager):
    use_in_migrations = True
    def create_user(self, email, full_name, password=None, **extra_fields):
        if not email:
            raise ValueError("البريد الإلكتروني مطلوب")
        email = self.normalize_email(email)
        username = extra_fields.pop("username", None)
        if not username:
            base = email.split("@")[0]
            candidate = base
            counter = 0
            while self.model.objects.filter(username=candidate).exists():
                counter += 1
                candidate = f"{base}{counter}"
            username = candidate
        user = self.model(email=email, full_name=full_name, username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, full_name, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_admin", True)
        if extra_fields.get("is_staff") is not True:
            raise ValueError("superuser لازم يكون is_staff=True")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("superuser لازم يكون is_superuser=True")
        return self.create_user(email, full_name, password, **extra_fields)
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('wareefa', 'وريفة'),
        ('project_owner', 'صاحبة مشروع'),
        ('supervisor', 'مشرفة'),
        ('admin', 'مديرة'),
        ('visitor', 'زائر'),
        ('courses_supervisor', 'مشرفة الدورات'),
        ('accounts_supervisor', 'مشرفة الحسابات'),
        ('projects_archiver', 'مرشفة المشاريع'),
    ]
    GOVERNORATE_CHOICES = [
        ('sanaa', 'صنعاء'),
        ('aden', 'عدن'),
        ('taiz', 'تعز'),
        ('ibb', 'إب'),
        ('hodeidah', 'الحديدة'),
    ]
    objects = CustomUserManager()
    full_name = models.CharField(max_length=150, verbose_name="الاسم الكامل")
    email = models.EmailField(unique=True, verbose_name="البريد الإلكتروني")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='wareefa')
    governorate = models.CharField(max_length=50, choices=GOVERNORATE_CHOICES, blank=True, null=True)
    bio = models.TextField(blank=True, null=True, verbose_name="نبذة تعريفية")
    profile_image = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True,
        default="profiles/default.png",
        verbose_name="صورة شخصية"
    )
    is_supervisor = models.BooleanField(default=False, verbose_name="مشرفة")
    is_admin = models.BooleanField(default=False, verbose_name="مديرة")
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]
    def __str__(self):
        return self.full_name or self.username
class Work(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="works")
    title = models.CharField(max_length=200, verbose_name="عنوان العمل", blank=True, null=True)
    description = models.TextField(blank=True, null=True, verbose_name="الوصف")
    image = models.ImageField(upload_to="works/", blank=True, null=True, verbose_name="صورة")
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    class Meta:
        verbose_name = "عمل سابق"
        verbose_name_plural = "أعمال سابقة"
    def __str__(self):
        return self.title or "عمل بدون عنوان"
class Certificate(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="certificates")
    title = models.CharField(max_length=200, verbose_name="اسم الشهادة", blank=True, null=True)
    issuer = models.CharField(max_length=200, verbose_name="الجهة المانحة", blank=True, null=True)
    file = models.FileField(
        upload_to="certificates/",
        validators=[validate_certificate_file],
        verbose_name="ملف الشهادة",
        blank=True,
        null=True
    )
    issued_at = models.DateField(verbose_name="تاريخ الإصدار", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    class Meta:
        verbose_name = "شهادة"
        verbose_name_plural = "شهادات"
    def __str__(self):
        return f"{self.title or 'شهادة بدون عنوان'} - {self.issuer or 'غير محدد'}"
