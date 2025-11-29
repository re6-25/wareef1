from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from projects.models import Project
from .models import Review
@login_required
def add_review(request, project_id):
    project = get_object_or_404(Project, id=project_id, status="approved")
    if request.method == "POST":
        rating = request.POST.get("rating")
        comment = request.POST.get("comment", "").strip()
        if rating and rating.isdigit() and 1 <= int(rating) <= 5:
            Review.objects.create(
                project=project,
                user=request.user,
                rating=int(rating),
                comment=comment
            )
            messages.success(request, "تم إضافة المراجعة بنجاح ✅")
        else:
            messages.error(request, "الرجاء إدخال تقييم صحيح من 1 إلى 5")
    return redirect("projects:project_detail", project_id=project.id)
