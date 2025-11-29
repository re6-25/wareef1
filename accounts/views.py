from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator
from django.db import IntegrityError, transaction
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
import logging
from .models import Work, Certificate, CustomUser
from .decorators import (
    admin_required, supervisor_required, wareefa_required,
    project_owner_required, visitor_required, accounts_supervisor_required
)
from .forms import (
    RegisterForm, UpdateProfileForm,
    EmailChangeForm, WorkForm, CertificateForm
)
from .services import send_activation_email, send_email_change_confirmation
logger = logging.getLogger(__name__)
def home(request):
    return render(request, "home.html")
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            try:
                with transaction.atomic():
                    user.save()
            except IntegrityError:
                form.add_error("email", "هذا البريد مستخدم بالفعل.")
                return render(request, "accounts/register.html", {"form": form})
            try:
                send_activation_email(request, user)
            except ValueError as e:
                messages.error(request, str(e))
                return redirect("accounts:register")
            except Exception:
                messages.error(request, "حدث خطأ غير متوقع أثناء إرسال البريد.")
                return redirect("accounts:register")
            messages.success(request, "تم التسجيل! تحقق من بريدك لتفعيل الحساب.")
            return redirect("accounts:login")
        else:
            messages.error(request, "من فضلك صحح الأخطاء بالأسفل.")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})
@login_required
def resend_activation(request):
    if request.user.is_active:
        messages.info(request, "حسابك مفعل بالفعل.")
        return redirect("accounts:home")
    try:
        send_activation_email(request, request.user)
        messages.success(request, "تم إرسال رابط التفعيل إلى بريدك الإلكتروني.")
    except Exception:
        messages.error(request, "تعذر إرسال رابط التفعيل.")
    return redirect("accounts:home")
def activate(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = CustomUser.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None
    if user is not None and default_token_generator.check_token(user, token):
        if not user.is_active:
            user.is_active = True
            user.save(update_fields=["is_active"])
            messages.success(request, "تم تفعيل حسابك. يمكنك الآن تسجيل الدخول.")
        else:
            messages.info(request, "الحساب مفعل بالفعل.")
        return redirect("accounts:login")
    return HttpResponse("رابط التفعيل غير صالح أو منتهي.")
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, username=email, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, "تم تسجيل الدخول بنجاح.")
                return redirect("accounts:home")
            else:
                messages.error(request, "الحساب غير مفعّل. تحقق من بريدك.")
        else:
            messages.error(request, "البريد أو كلمة المرور غير صحيحة.")
    return render(request, "accounts/login.html")
@login_required
@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "تم تسجيل الخروج بنجاح.")
    return redirect("accounts:home")
def portfolio_view(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    works = user.works.all()
    certificates = user.certificates.all()
    return render(request, "accounts/portfolio.html", {
        "user": user,
        "works": works,
        "certificates": certificates
    })
@login_required
def profile_view(request):
    return render(request, "accounts/profile.html", {"user": request.user})
@login_required
def profile_edit(request):
    if request.method == "POST":
        form = UpdateProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "تم تحديث البروفايل بنجاح")
            return redirect("accounts:profile")
    else:
        form = UpdateProfileForm(instance=request.user)
    return render(request, "accounts/profile_edit.html", {"form": form})
@login_required
def account_settings(request):
    return render(request, "accounts/account_settings.html")
@login_required
def request_email_change(request):
    if request.method == "POST":
        form = EmailChangeForm(request.POST)
        if form.is_valid():
            new_email = form.cleaned_data["new_email"]
            try:
                send_email_change_confirmation(request, request.user, new_email)
            except Exception:
                messages.error(request, "تعذر إرسال تأكيد تغيير البريد.")
                return redirect("accounts:email_change_sent")
            return redirect("accounts:email_change_sent")
    else:
        form = EmailChangeForm()
    return render(request, "accounts/request_email_change.html", {"form": form})
@login_required
def email_change_sent(request):
    return render(request, "accounts/email_change_sent.html")
@login_required
def email_change_confirmed(request):
    new_email = request.GET.get("email")
    uidb64 = request.GET.get("uidb64")
    token = request.GET.get("token")
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = CustomUser.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None
    if user and default_token_generator.check_token(user, token):
        if CustomUser.objects.filter(email=new_email).exclude(pk=user.pk).exists():
            return HttpResponse("هذا البريد مستخدم بالفعل")
        user.email = new_email
        user.save(update_fields=["email"])
        messages.success(request, "تم تغيير بريدك الإلكتروني بنجاح.")
        return render(request, "accounts/email_change_confirmed.html")
    else:
        return HttpResponse("رابط غير صالح أو منتهي.")
@login_required
def delete_work(request, pk):
    work = get_object_or_404(Work, pk=pk, user=request.user)
    work.delete()
    messages.success(request, "تم حذف العمل")
    return redirect("accounts:my_portfolio")
@login_required
def delete_certificate(request, pk):
    cert = get_object_or_404(Certificate, pk=pk, user=request.user)
    cert.delete()
    messages.success(request, "تم حذف الشهادة")
    return redirect("accounts:my_portfolio")
@login_required
def add_work(request):
    if request.method == "POST":
        form = WorkForm(request.POST, request.FILES)
        if form.is_valid():
            work = form.save(commit=False)
            work.user = request.user
            work.save()
            messages.success(request, "تمت إضافة العمل بنجاح")
            return redirect("accounts:my_portfolio")
    else:
        form = WorkForm()
    return render(request, "accounts/add_work.html", {"form": form})
@login_required
def edit_work(request, pk):
    work = get_object_or_404(Work, pk=pk, user=request.user)
    if request.method == "POST":
        form = WorkForm(request.POST, request.FILES, instance=work)
        if form.is_valid():
            form.save()
            messages.success(request, "تم تعديل العمل بنجاح")
            return redirect("accounts:my_portfolio")
    else:
        form = WorkForm(instance=work)
    return render(request, "accounts/edit_work.html", {"form": form})
@login_required
def add_certificate(request):
    if request.method == "POST":
        form = CertificateForm(request.POST, request.FILES)
        if form.is_valid():
            cert = form.save(commit=False)
            cert.user = request.user
            cert.save()
            messages.success(request, "تمت إضافة الشهادة بنجاح")
            return redirect("accounts:my_portfolio")
    else:
        form = CertificateForm()
    return render(request, "accounts/add_certificate.html", {"form": form})
@login_required
def edit_certificate(request, pk):
    cert = get_object_or_404(Certificate, pk=pk, user=request.user)
    if request.method == "POST":
        form = CertificateForm(request.POST, request.FILES, instance=cert)
        if form.is_valid():
            form.save()
            messages.success(request, "تم تعديل الشهادة بنجاح")
            return redirect("accounts:my_portfolio")
    else:
        form = CertificateForm(instance=cert)
    return render(request, "accounts/edit_certificate.html", {"form": form})
@accounts_supervisor_required
def manage_users(request):
    return render(request, "accounts/manage_users.html")
@supervisor_required
def review_projects(request):
    return render(request, "accounts/review_projects.html")
@wareefa_required
def add_project(request):
    return render(request, "accounts/add_project.html")
@project_owner_required
def my_projects(request):
    return render(request, "accounts/my_projects.html")
@visitor_required
def visitor_home(request):
    return render(request, "home.html")
def auth_choice(request):
    return render(request, "accounts/login_register_choice.html")
@login_required
def my_portfolio(request):
    works = Work.objects.filter(user=request.user)
    certificates = Certificate.objects.filter(user=request.user)
    return render(request, "accounts/portfolio.html", {
        "works": works,
        "certificates": certificates,
    })
def wareefat_list(request):
    wareefat = CustomUser.objects.filter(role="wareefa")
    return render(request, "accounts/wareefat_list.html", {"wareefat": wareefat})
