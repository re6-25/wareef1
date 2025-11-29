from django.db import models
from django.conf import settings
from .models import TrainingKit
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
