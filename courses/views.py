from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Course, Enrollment, Lesson, Category
from .forms import CourseForm
from notifications.models import Notification
from django.shortcuts import get_object_or_404, render
from .models import Course, Enrollment
from kits.models import TrainingKit
from accounts.models import Certificate
@login_required
def add_course(request):
    if getattr(request.user, "role", "") not in ["supervisor", "admin", "courses_supervisor"]:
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
@login_required
def course_list(request):
    courses = Course.objects.select_related("instructor").all()
    categories = Category.objects.all()
    query = request.GET.get("q")
    if query:
        courses = courses.filter(Q(title__icontains=query) | Q(description__icontains=query))
    category = request.GET.get("category")
    if category:
        courses = courses.filter(category__name=category)
    instructor = request.GET.get("instructor")
    if instructor:
        courses = courses.filter(instructor__full_name__icontains=instructor)
    return render(request, "courses/course_list.html", {
        "courses": courses,
        "categories": categories,
        "query": query,
        "category": category,
        "instructor": instructor,
    })
@login_required
def course_detail(request, course_id):
    course = get_object_or_404(
        Course.objects.select_related("instructor").prefetch_related("lessons", "outcomes"),
        id=course_id
    )
    enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
    kits = course.kits.filter(available=True)
    outcomes = course.outcomes.all()

    return render(request, "courses/course_detail.html", {
        "course": course,
        "lessons": course.lessons.all(),
        "kits": kits,
        "enrolled": enrolled,
        "outcomes": outcomes,
    })

@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
    if created:
        Notification.objects.create(
            user=request.user,
            project=None,
            message=f"✅ تم تسجيلك في الدورة: {course.title}",
            notification_type="system"
        )
        messages.success(request, f"✅ تم تسجيلك في الدورة: {course.title}")
    else:
        messages.info(request, f"ℹ️ أنت مسجل بالفعل في الدورة: {course.title}")
    return redirect("courses:course_detail", course_id=course.id)
@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(user=request.user).select_related("course")
    return render(request, "courses/my_courses.html", {"enrollments": enrollments})
@login_required
def instructor_certificates(request):
    student_ids = (
        Enrollment.objects
        .filter(course__instructor=request.user)
        .values_list("user_id", flat=True)
        .distinct()
    )
    certificates = Certificate.objects.filter(user_id__in=student_ids).select_related("user")
    return render(request, "courses/instructor_certificates.html", {"certificates": certificates})
@login_required
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.user.role not in ["supervisor", "admin", "courses_supervisor"]:
        messages.error(request, "🚫 غير مسموح لك بتعديل الدورات.")
        return redirect("courses:course_list")
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ تم تعديل الدورة بنجاح.")
            return redirect("courses:course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "courses/edit_course.html", {"form": form, "course": course})
@login_required
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.user.role not in ["supervisor", "admin", "courses_supervisor"]:
        messages.error(request, "🚫 غير مسموح لك بحذف الدورات.")
        return redirect("courses:course_list")
    if request.method == "POST":
        course.delete()
        messages.success(request, "🗑 تم حذف الدورة بنجاح.")
        return redirect("courses:course_list")
    return redirect("courses:course_detail", course_id=course.id)
