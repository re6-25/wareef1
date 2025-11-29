from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import TrainingKit, Cart, CartItem
def add_to_cart(request, kit_id):
    kit = get_object_or_404(TrainingKit, id=kit_id)
    cart, created = Cart.objects.get_or_create(student=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, kit=kit)
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, f"تمت إضافة {kit.name} إلى السلة.")
    return redirect("kits:cart_detail")
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(student=request.user)
    return render(request, "kits/cart_detail.html", {"cart": cart})
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__student=request.user)
    item.delete()
    messages.success(request, "تمت إزالة العنصر من السلة.")
    return redirect("kits:cart_detail")
def checkout(request):
    cart = get_object_or_404(Cart, student=request.user)
    if not cart.items.exists():
        messages.error(request, "سلتك فارغة.")
        return redirect("kits:cart_detail")
    trainer_orders = {}
    for item in cart.items.all():
        trainer_email = item.kit.trainer_email
        if trainer_email not in trainer_orders:
            trainer_orders[trainer_email] = []
        trainer_orders[trainer_email].append(item)
    for trainer_email, items in trainer_orders.items():
        kits_list = "\n".join([f"- {i.kit.name} (x{i.quantity})" for i in items])
        send_mail(
            subject="طلب حقيبة جديدة",
            message=f"""
الطالبة: {request.user.get_full_name()}
البريد: {request.user.email}
قائمة الحقائب المطلوبة:
{kits_list}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[trainer_email],
            fail_silently=False,
        )
    all_kits = "\n".join([f"- {item.kit.name} (x{item.quantity})" for item in cart.items.all()])
    send_mail(
        subject="تم استلام طلبك - أكاديمية وريف",
        message=f"""
مرحباً {request.user.get_full_name()},
تم استلام طلبك للحقائب التالية:
{all_kits}
سيتم التواصل معك من قبل المدربات في أقرب وقت 🌸
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[request.user.email],
        fail_silently=False,
    )
    cart.items.all().delete()
    messages.success(request, "تم تأكيد طلبك، وأُرسلت التفاصيل للمدربات.")
    return redirect("kits:kit_list")
