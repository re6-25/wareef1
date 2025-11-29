from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from .models import Category, Project, ProjectImage
from .forms import ProjectForm
from notifications.models import Notification
from accounts.decorators import wareefa_required, supervisor_required, projects_archiver_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Project
@login_required
def delete_project(request, project_id):
    if request.user.role != "admin":
        messages.error(request, "غير مسموح لك بحذف المشاريع.")
        return redirect("projects:manage_projects")
    project = get_object_or_404(Project, id=project_id)
    project.delete()
    messages.success(request, "تم حذف المشروع بنجاح.")
    return redirect("projects:manage_projects")
@login_required
def home(request):
    return render(request, "home.html")
from .forms import ProjectFilterForm
def project_list(request):
    qs = Project.objects.filter(status=Project.STATUS_APPROVED, archived=False).select_related("category", "owner", "approved_by").prefetch_related("images")
    form = ProjectFilterForm(request.GET or None)
    if form.is_valid():
        q = form.cleaned_data.get("q", "").strip()
        category = form.cleaned_data.get("category")
        governorate = form.cleaned_data.get("governorate", "").strip()
        sort = form.cleaned_data.get("sort", "latest")
        if q:
            qs = qs.filter(
                Q(title__icontains=q)
                | Q(description__icontains=q)
                | Q(owner__username__icontains=q)
                | Q(owner__full_name__icontains=q)
                | Q(category__name__icontains=q)
                | Q(governorate__icontains=q)
            )
        if category:
            qs = qs.filter(category=category)
        if governorate:
            qs = qs.filter(governorate=governorate)
        if sort == "oldest":
            qs = qs.order_by("created_at")
        elif sort == "title":
            qs = qs.order_by("title")
        else:
            qs = qs.order_by("-created_at")
    paginator = Paginator(qs, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "projects/project_list.html", {"projects": page_obj, "form": form})
def project_detail(request, project_id):
    project = get_object_or_404(
        Project.objects.select_related("category", "owner").prefetch_related("images"),
        id=project_id,
        status=Project.STATUS_APPROVED,
        archived=False,
    )
    return render(request, "projects/project_detail.html", {"project": project})
@wareefa_required
def add_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            with transaction.atomic():
                project = form.save(commit=False)
                project.owner = request.user
                project.status = Project.STATUS_PENDING
                project.save()
                files = request.FILES.getlist("images")
                for f in files:
                    ProjectImage.objects.create(project=project, image=f)
            messages.success(request, "تم رفع المشروع بنجاح، بانتظار مراجعة المشرفة.")
            return redirect("projects:project_list")
    else:
        form = ProjectForm()
    return render(request, "projects/add_project.html", {"form": form})
@supervisor_required
def manage_projects(request):
    projects = Project.objects.filter(status=Project.STATUS_PENDING, archived=False).order_by("-created_at")
    return render(request, "projects/manage_projects.html", {"projects": projects})
@supervisor_required
@require_POST
def approve_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.mark_approved(request.user)
    Notification.objects.create(
        user=project.owner,
        project=project,
        message=f"تم قبول مشروعك: {project.title}"
    )
    messages.success(request, f"تم قبول المشروع: {project.title}")
    return redirect("projects:manage_projects")
@supervisor_required
@require_POST
def reject_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.status = Project.STATUS_REJECTED
    project.save(update_fields=["status"])
    Notification.objects.create(
        user=project.owner,
        project=project,
        message=f"تم رفض مشروعك: {project.title}"
    )
    messages.warning(request, f"تم رفض المشروع: {project.title}")
    return redirect("projects:manage_projects")

@projects_archiver_required
@require_POST
def archive_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.archive()
    messages.info(request, f"تم أرشفة المشروع: {project.title}")
    return redirect("projects:manage_projects")

@projects_archiver_required
@require_POST
def unarchive_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.unarchive()
    messages.success(request, f"تم إلغاء أرشفة المشروع: {project.title}")
    return redirect("projects:manage_projects")
