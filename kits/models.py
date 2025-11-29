from django.db import models
from django.conf import settings
from courses.models import Course
class TrainingKit(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم الحقيبة")
    description = models.TextField(verbose_name="وصف الحقيبة")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="السعر")
    available = models.BooleanField(default=True, verbose_name="متاحة")
    image = models.ImageField(upload_to="kits/main/", blank=True, null=True, verbose_name="الصورة الرئيسية")  # صورة أساسية

    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="kits",
        verbose_name="المدربة"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="kits",
        verbose_name="الدورة"
    )

    def __str__(self):
        return f"{self.name} ({self.course.title})"
class KitImage(models.Model):
    kit = models.ForeignKey(TrainingKit, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="kits/gallery/", verbose_name="صورة إضافية")
    caption = models.CharField(max_length=200, blank=True, null=True, verbose_name="وصف الصورة")

    def __str__(self):
        return f"صورة {self.kit.name}"

class KitOrder(models.Model):
    kit = models.ForeignKey(TrainingKit, on_delete=models.CASCADE, related_name="orders")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.student.email} طلب {self.kit.name}"
class Cart(models.Model):
    student = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"سلة {self.student.email}"
    def total_price(self):
        return sum(item.total_price() for item in self.items.all())
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    kit = models.ForeignKey(TrainingKit, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def __str__(self):
        return f"{self.quantity} × {self.kit.name}"
    def total_price(self):
        return self.quantity * self.kit.price
