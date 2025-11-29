import logging
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from .models import CustomUser
logger = logging.getLogger(__name__)
from django.template.loader import render_to_string, TemplateDoesNotExist
from smtplib import SMTPRecipientsRefused, SMTPAuthenticationError, SMTPException
def send_activation_email(request, user):
    domain = get_current_site(request).domain
    scheme = request.scheme
    subject = "تفعيل حسابك في منصة وريف"
    context = {
        "user": user,
        "domain": domain,
        "scheme": scheme,
        "uidb64": urlsafe_base64_encode(force_bytes(user.pk)),
        "token": default_token_generator.make_token(user),
    }
    try:
        text_message = render_to_string("accounts/activation_email.txt", context)
    except TemplateDoesNotExist:
        text_message = f"لتفعيل حسابك اضغطي على الرابط: {scheme}://{domain}/accounts/activate/{context['uidb64']}/{context['token']}/"
    html_message = render_to_string("accounts/activation_email.html", context)
    email = EmailMultiAlternatives(
        subject,
        text_message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
    )
    email.attach_alternative(html_message, "text/html")
    try:
        email.send()
    except SMTPRecipientsRefused:
        raise ValueError("البريد الإلكتروني المدخل غير صحيح أو غير موجود.")
    except SMTPAuthenticationError:
        raise ValueError("تعذر تسجيل الدخول لخادم البريد. تحقق من اسم المستخدم وكلمة المرور.")
    except SMTPException as e:
        raise ValueError(f"تعذر إرسال البريد: {str(e)}")
    except Exception:
        raise ValueError("حدث خطأ غير متوقع أثناء إرسال البريد.")
def send_welcome_email(user):
    subject = "مرحباً بك في منصة وريف"
    message = f"مرحباً {user.full_name},\n\nتم إنشاء حسابك بنجاح في منصة وريف."
    email = EmailMultiAlternatives(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
    )
    try:
        email.send()
    except Exception as e:
        logger.exception("Failed to send welcome email to %s: %s", user.email, str(e))
def send_email_change_confirmation(request, user, new_email):
    domain = get_current_site(request).domain
    scheme = request.scheme
    uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    context = {
        "user": user,
        "domain": domain,
        "scheme": scheme,
        "uidb64": uidb64,
        "token": token,
        "new_email": new_email,
    }
    subject = "تأكيد تغيير بريدك الإلكتروني"
    text_message = render_to_string("accounts/email_change_email.txt", context)
    html_message = render_to_string("accounts/email_change_email.html", context)
    email = EmailMultiAlternatives(
        subject,
        text_message,
        settings.DEFAULT_FROM_EMAIL,
        [new_email],
    )
    email.attach_alternative(html_message, "text/html")
    try:
        email.send()
    except Exception as e:
        logger.exception("Failed to send email-change confirmation to %s: %s", new_email, str(e))
        raise
