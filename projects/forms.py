from django import forms
from .models import Project, Category, ProjectImage
from PIL import Image
class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True
class ProjectForm(forms.ModelForm):
    """
    فورم إضافة مشروع جديد
    - يتحقق من عنوان، وصف، تصنيف، محافظة
    - يتحقق من الصور: النوع، الحجم، وعدد الملفات
    """
    images = forms.ImageField(
        required=False,
        widget=MultiFileInput(attrs={"multiple": True, "class": "form-control"}),
        label="صور المشروع",
    )
    class Meta:
        model = Project
        fields = ["title", "description", "category", "governorate"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "عنوان المشروع"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4, "placeholder": "وصف المشروع"}
            ),
            "category": forms.Select(attrs={"class": "form-select"}),
            "governorate": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "المحافظة"}
            ),
        }
    def clean_images(self):
        """
        التحقق من الصور:
        - لا تزيد عن 6 صور
        - الحجم أقل من 5MB
        - النوع jpg/png
        - الصورة صالحة (تفتح بـ PIL)
        """
        files = self.files.getlist("images")
        if len(files) > 6:
            raise forms.ValidationError("❌ لا يمكن رفع أكثر من 6 صور")
        for f in files:
            if f.size > 5 * 1024 * 1024:
                raise forms.ValidationError("❌ حجم الملف أكبر من 5MB")
            if f.content_type not in ("image/jpeg", "image/png"):
                raise forms.ValidationError("❌ نوع الملف غير مدعوم (فقط JPG/PNG)")
            try:
                img = Image.open(f)
                img.verify()
            except Exception:
                raise forms.ValidationError("❌ الملف ليس صورة صالحة")
        return files
class ProjectFilterForm(forms.Form):
    """
    فورم الفلترة والبحث (قائمة المشاريع)
    """
    q = forms.CharField(
        required=False,
        label="بحث بالكلمات",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "عنوان/وصف/اسم الوريفة"}
        ),
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.none(),
        required=False,
        label="التصنيف",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    governorate = forms.CharField(
        required=False,
        label="المحافظة",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "المحافظة"}
        ),
    )
    sort = forms.ChoiceField(
        required=False,
        label="ترتيب",
        choices=[("latest", "الأحدث"), ("oldest", "الأقدم"), ("title", "العنوان")],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].queryset = Category.objects.all()
