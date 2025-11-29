from django import forms
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description", "image", "category", "start_date", "end_date"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "عنوان الدورة"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "وصف الدورة"}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "start_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "end_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
@login_required
def add_course(request):
    if getattr(request.user, "role", "") not in ["supervisor", "admin"]:
        messages.error(request, "🚫 لا تملك صلاحية إضافة دورة.")
        return redirect("courses:course_list")
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, "✅ تم إضافة الدورة بنجاح.")
            return redirect("courses:course_list")
    else:
        form = CourseForm()
    return render(request, "courses/add_course.html", {"form": form})
