from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from django.utils.html import format_html
from django.contrib import messages
import logging
from projects.models import Project
User = get_user_model()
logger = logging.getLogger(__name__)
def activate_users(modeladmin, request, queryset):
    updated = queryset.update(is_active=True)
    messages.success(request, f"{updated} حساب تم تفعيله")
    logger.info("Admin %s activated %d users", request.user.email, updated)
def deactivate_users(modeladmin, request, queryset):
    updated = queryset.update(is_active=False)
    messages.success(request, f"{updated} حساب تم تعطيله")
    logger.info("Admin %s deactivated %d users", request.user.email, updated)
def make_supervisor(modeladmin, request, queryset):
    updated = queryset.update(role='supervisor', is_supervisor=True)
    messages.success(request, f"{updated} حساب تم ترفيعها إلى مشرفة")
    logger.warning("Admin %s changed role to supervisor for %d users", request.user.email, updated)
def make_admin(modeladmin, request, queryset):
    if not request.user.is_superuser:
        messages.error(request, "فقط superuser يمكنه ترفيع مستخدمين إلى مديرة.")
        return
    updated = queryset.update(role='admin', is_staff=True, is_superuser=True, is_admin=True)
    messages.success(request, f"{updated} حساب تم ترفيعها إلى مديرة")
    logger.warning("Superuser %s elevated %d users to superuser", request.user.email, updated)
def make_wareefa(modeladmin, request, queryset):
    updated = queryset.update(role='wareefa', is_staff=False, is_superuser=False, is_supervisor=False, is_admin=False)
    messages.success(request, f"{updated} حساب تم تحويله إلى وريفة")
    logger.info("Admin %s demoted %d users to wareefa", request.user.email, updated)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    actions = [activate_users, deactivate_users, make_supervisor, make_admin, make_wareefa]
    list_display = (
        'profile_thumbnail', 'email', 'full_name', 'role', 'governorate',
        'is_active', 'is_staff', 'is_supervisor', 'is_admin',
        'project_count', 'work_count', 'certificate_count'
    )
    list_display_links = ('email', 'full_name')
    list_filter = ('role', 'governorate', 'is_active', 'is_staff', 'is_superuser', 'is_supervisor', 'is_admin', 'groups')
    search_fields = ('email', 'full_name', 'username')
    ordering = ('email',)
    readonly_fields = ('last_login', 'date_joined', 'profile_preview')
    fieldsets = (
        (None, {
            'fields': (
                'email', 'password', 'full_name', 'username',
                'role', 'governorate', 'bio', 'profile_image', 'profile_preview'
            )
        }),
        ('Permissions', {
            'fields': (
                'is_active', 'is_staff', 'is_superuser',
                'is_supervisor', 'is_admin',
                'groups', 'user_permissions'
            )
        }),
        ('Dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email', 'full_name', 'username',
                'role', 'governorate', 'bio', 'profile_image',
                'password1', 'password2'
            )
        }),
    )
    def profile_thumbnail(self, obj):
        if obj.profile_image:
            return format_html('<img src="{}" style="width:40px;height:40px;border-radius:50%;" />', obj.profile_image.url)
        return "-"
    profile_thumbnail.short_description = "الصورة"
    def profile_preview(self, obj):
        if obj.profile_image:
            return format_html('<img src="{}" style="max-width:120px;max-height:120px;border-radius:6px;" />', obj.profile_image.url)
        return "لا توجد صورة"
    profile_preview.short_description = "معاينة الصورة"
    def project_count(self, obj):
        return Project.objects.filter(owner=obj).count()
    project_count.short_description = "عدد المشاريع"
    def work_count(self, obj):
        return obj.works.count()
    work_count.short_description = "عدد الأعمال"
    def certificate_count(self, obj):
        return obj.certificates.count()
    certificate_count.short_description = "عدد الشهادات"
