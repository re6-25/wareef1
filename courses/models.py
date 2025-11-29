from django.db import models
from django.conf import settings
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="التصنيف")
    class Meta:
        ordering = ["name"]
        verbose_name = "تصنيف"
        verbose_name_plural = "تصنيفات"
    def __str__(self):
        return self.name
class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان الدورة")
    description = models.TextField(verbose_name="وصف الدورة")
    image = models.ImageField(upload_to="courses/", blank=True, null=True, verbose_name="صورة الدورة")
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="courses",
        verbose_name="المدربة"
    )
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="التصنيف")
    start_date = models.DateField(blank=True, null=True, verbose_name="تاريخ البداية")
    end_date = models.DateField(blank=True, null=True, verbose_name="تاريخ النهاية")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "دورة"
        verbose_name_plural = "دورات"
    def __str__(self):
        return self.title
class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200, verbose_name="عنوان الدرس")
    content = models.TextField(verbose_name="المحتوى")
    video_url = models.URLField(blank=True, null=True, verbose_name="رابط الفيديو")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["created_at"]
        verbose_name = "درس"
        verbose_name_plural = "دروس"
    def __str__(self):
        return f"{self.course.title} - {self.title}"
class Enrollment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    class Meta:
        unique_together = ("user", "course")
        verbose_name = "تسجيل"
        verbose_name_plural = "تسجيلات"
    def __str__(self):
        return f"{self.user} ↔ {self.course}"
class CourseOutcome(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="outcomes")
    image = models.ImageField(upload_to="course_outcomes/")
    caption = models.CharField(max_length=255, blank=True, null=True)
    def __str__(self):
        return f"مخرج {self.course.title}"
