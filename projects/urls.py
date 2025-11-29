from django.urls import path
from . import views
app_name = "projects"
urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.project_list, name="project_list"),
    path("projects/add/", views.add_project, name="add_project"),
    path("projects/<int:project_id>/", views.project_detail, name="project_detail"),
    path("projects/manage/", views.manage_projects, name="manage_projects"),
    path("projects/approve/<int:project_id>/", views.approve_project, name="approve_project"),
    path("projects/reject/<int:project_id>/", views.reject_project, name="reject_project"),
        path("delete/<int:project_id>/", views.delete_project, name="delete_project"),
    path("projects/archive/<int:project_id>/", views.archive_project, name="archive_project"),
    path("projects/unarchive/<int:project_id>/", views.unarchive_project, name="unarchive_project"),
]
