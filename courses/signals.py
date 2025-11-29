from notifications.models import Notification
@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    enrollment, created = Enrollment.objects.get_or_create(
        user=request.user,
        course=course
    )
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
