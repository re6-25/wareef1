from django.urls import path
from . import views
app_name = "courses"
urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("add/", views.add_course, name="add_course"),
    path("<int:course_id>/", views.course_detail, name="course_detail"),
    path("<int:course_id>/enroll/", views.enroll_course, name="enroll_course"),
    path("my/", views.my_courses, name="my_courses"),
    path("instructor/certificates/", views.instructor_certificates, name="instructor_certificates"),
    path("<int:course_id>/edit/", views.edit_course, name="edit_course"),
    path("<int:course_id>/delete/", views.delete_course, name="delete_course"),
]
