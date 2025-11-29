from django.contrib import admin
from .models import Project, Category, ProjectImage
class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "category", "status", "governorate", "created_at")
    list_filter = ("status", "category", "governorate")
    search_fields = ("title", "description", "owner__username", "owner__full_name")
    inlines = [ProjectImageInline]
admin.site.register(Category)
admin.site.register(Project, ProjectAdmin)
