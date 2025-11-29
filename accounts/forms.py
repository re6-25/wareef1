from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Work, Certificate
from PIL import Image
import imghdr
class RegisterForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'الاسم الكامل'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'البريد الإلكتروني'})
    )
    governorate = forms.ChoiceField(
        choices=CustomUser.GOVERNORATE_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    bio = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'نبذة تعريفية'})
    )
    profile_image = forms.ImageField(required=False)
    password1 = forms.CharField(
        label="كلمة المرور",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'كلمة المرور'})
    )
    password2 = forms.CharField(
        label="تأكيد كلمة المرور",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'تأكيد كلمة المرور'})
    )
    class Meta:
        model = CustomUser
        fields = [
            'full_name',
            'email',
            'governorate',
            'bio',
            'profile_image',
            'password1',
            'password2'
        ]
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("هذا البريد مستخدم بالفعل.")
        return email
    def clean_profile_image(self):
        img = self.cleaned_data.get('profile_image')
        if img:
            max_size = 5 * 1024 * 1024
            if img.size > max_size:
                raise ValidationError("حجم الصورة كبير جداً (أقصى 5MB).")
            try:
                img.seek(0)
                file_type = imghdr.what(img)
            except Exception:
                file_type = None
            if file_type not in ("jpeg", "png"):
                raise ValidationError("نوع الملف غير مدعوم. الرجاء رفع صورة (JPEG أو PNG).")
            try:
                img.seek(0)
                image = Image.open(img)
                image.verify()
                img.seek(0)
            except Exception:
                raise ValidationError("ملف الصورة غير صالح.")
        return img
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'wareefa'
        base = self.cleaned_data.get("email").split('@')[0]
        username = base
        counter = 0
        while CustomUser.objects.filter(username=username).exists():
            counter += 1
            username = f"{base}{counter}"
        user.username = username
        if commit:
            user.save()
        return user
class UpdateProfileForm(forms.ModelForm):
    full_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'الاسم الكامل'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'البريد الإلكتروني'})
    )
    governorate = forms.ChoiceField(
        choices=CustomUser.GOVERNORATE_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    bio = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'نبذة تعريفية'})
    )
    profile_image = forms.ImageField(required=False)
    class Meta:
        model = CustomUser
        fields = ['full_name', 'email', 'governorate', 'bio', 'profile_image']
    def clean_email(self):
        email = self.cleaned_data.get("email")
        qs = CustomUser.objects.filter(email=email).exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError("هذا البريد مستخدم بالفعل.")
        return email
class EmailChangeForm(forms.Form):
    new_email = forms.EmailField(
        label="البريد الإلكتروني الجديد",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "example@email.com"
        })
    )
    def clean_new_email(self):
        email = self.cleaned_data.get("new_email")
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("هذا البريد مستخدم بالفعل.")
        return email
class WorkForm(forms.ModelForm):
    class Meta:
        model = Work
        fields = ["title", "description", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "عنوان العمل"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "وصف العمل"}),
        }
class CertificateForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = ["title", "issuer", "file", "issued_at"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "اسم الشهادة"}),
            "issuer": forms.TextInput(attrs={"class": "form-control", "placeholder": "الجهة المانحة"}),
            "issued_at": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
