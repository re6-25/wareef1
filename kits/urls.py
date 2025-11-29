from django.urls import path
from . import views
app_name = "kits"
urlpatterns = [
    path("", views.kit_list, name="kit_list"),
    path("cart/", views.cart_detail, name="cart_detail"),
    path("add/", views.add_kit, name="add_kit"), 
    path("cart/add/<int:kit_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/checkout/", views.checkout, name="checkout"),
    path("trainer/orders/", views.trainer_orders, name="trainer_orders"),
    path("<int:kit_id>/", views.kit_detail, name="kit_detail"),

]
