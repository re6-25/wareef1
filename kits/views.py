from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.decorators import login_required
from .models import TrainingKit, KitOrder, Cart, CartItem
from django.contrib.auth.decorators import login_required
from .forms import TrainingKitForm

def kit_list(request):
    kits = TrainingKit.objects.filter(available=True)
    return render(request, "kits/kit_list.html", {"kits": kits})
@login_required
def add_to_cart(request, kit_id):
    kit = get_object_or_404(TrainingKit, id=kit_id)
    cart, created = Cart.objects.get_or_create(student=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, kit=kit)
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, f"تمت إضافة {kit.name} إلى السلة.")
    return redirect("kits:cart_detail")
@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(student=request.user)
    return render(request, "kits/cart_detail.html", {"cart": cart})
@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__student=request.user)
    item.delete()
    messages.success(request, "تمت إزالة العنصر من السلة.")
    return redirect("kits:cart_detail")
@login_required
def checkout(request):
    cart = get_object_or_404(Cart, student=request.user)
    if not cart.items.exists():
        messages.error(request, "سلتك فارغة.")
        return redirect("kits:cart_detail")
    trainer_orders = {}
    for item in cart.items.all():
        trainer = item.kit.course.instructor
        if trainer not in trainer_orders:
            trainer_orders[trainer] = []
        trainer_orders[trainer].append(item)
        # إنشاء سجل طلب لكل عنصر (بعدد الكمية)
        for _ in range(item.quantity):
            KitOrder.objects.create(kit=item.kit, student=request.user)
    for trainer, items in trainer_orders.items():
        kits_list = "\n".join([f"- {i.kit.name} (x{i.quantity})" for i in items])
        send_mail(
            subject="طلب حقيبة جديدة",
            message=f"""
الطالبة: {request.user.get_full_name()}
البريد: {request.user.email}
الحقائب المطلوبة:
{kits_list}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[trainer.email],
            fail_silently=False,
        )
    all_kits = "\n".join([f"- {item.kit.name} (x{item.quantity})" for item in cart.items.all()])
    send_mail(
        subject="تم استلام طلبك - أكاديمية وريف",
        message=f"""
مرحباً {request.user.get_full_name()},
تم استلام طلبك للحقائب التالية:
{all_kits}
سيتم التواصل معك قريباً
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[request.user.email],
        fail_silently=False,
    )
    cart.items.all().delete()
    messages.success(request, "تم تأكيد طلبك.")
    return redirect("kits:kit_list")
@login_required
def trainer_orders(request):
    orders = KitOrder.objects.filter(kit__course__instructor=request.user).select_related("kit", "student")
    return render(request, "kits/trainer_orders.html", {"orders": orders})
@login_required
def kit_detail(request, kit_id):
    kit = get_object_or_404(TrainingKit, id=kit_id, available=True)
    return render(request, "kits/kit_detail.html", {"kit": kit})

@login_required
def add_kit(request):
    if request.method == "POST":
        form = TrainingKitForm(request.POST)
        if form.is_valid():
            kit = form.save(commit=False)
            # تعيين مدربة الحقيبة كمدربة الدورة لضمان إرسال الطلبات لها
            kit.trainer = kit.course.instructor
            # السماح لمدربة الدورة نفسها بالإضافة، أو للأدوار الإدارية
            allowed_roles = ["admin", "supervisor", "courses_supervisor"]
            if request.user == kit.course.instructor or getattr(request.user, "role", "") in allowed_roles:
                kit.save()
                messages.success(request, "✅ تم إضافة الحقيبة بنجاح.")
                return redirect("kits:kit_list")
            else:
                messages.error(request, "🚫 غير مسموح لك بإضافة حقيبة لهذه الدورة.")
                return redirect("kits:kit_list")
    else:
        form = TrainingKitForm()

    return render(request, "kits/add_kit.html", {"form": form})
