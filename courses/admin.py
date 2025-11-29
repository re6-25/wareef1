from django.contrib import admin
from .models import Course, Lesson, Enrollment, CourseOutcome

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

class CourseOutcomeInline(admin.TabularInline):
    model = CourseOutcome
    extra = 1

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor", "start_date", "end_date", "created_at", "student_count")
    search_fields = ("title", "description", "instructor__full_name")
    list_filter = ("start_date", "end_date")
    inlines = [LessonInline, CourseOutcomeInline]
    def student_count(self, obj):
        return obj.enrollments.count()

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "enrolled_at", "completed")
    list_filter = ("completed", "enrolled_at")
    search_fields = ("user__full_name", "course__title")

admin.site.register(Enrollment, EnrollmentAdmin)
