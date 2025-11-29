from django.contrib import admin
from .models import TrainingKit, KitOrder, Cart, CartItem
@admin.register(TrainingKit)
class TrainingKitAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "available", "trainer")
    list_filter = ("available", "trainer")
    search_fields = ("name", "description")
@admin.register(KitOrder)
class KitOrderAdmin(admin.ModelAdmin):
    list_display = ("kit", "student", "created_at")
    list_filter = ("created_at", "kit")
    search_fields = ("student__email", "kit__name")
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("student", "created_at")
    search_fields = ("student__email",)
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("cart", "kit", "quantity")
    list_filter = ("kit",)
