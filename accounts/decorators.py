from django.shortcuts import redirect
from django.contrib import messages
def role_required(allowed_roles=None):
    if allowed_roles is None:
        allowed_roles = []
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, "يلزم تسجيل الدخول للوصول إلى هذه الصفحة.")
                return redirect("accounts:login")
            role = getattr(request.user, "role", None)
            if role not in allowed_roles:
                messages.error(request, "لا تملك صلاحية الدخول إلى هذه الصفحة.")
                return redirect("home")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
def admin_required(view_func):
    return role_required(allowed_roles=["admin"])(view_func)
def supervisor_required(view_func):
    return role_required(allowed_roles=["supervisor", "admin"])(view_func)
def wareefa_required(view_func):
    return role_required(allowed_roles=["wareefa", "supervisor", "admin"])(view_func)
def project_owner_required(view_func):
    return role_required(allowed_roles=["project_owner", "supervisor", "admin"])(view_func)
def visitor_required(view_func):
    return role_required(allowed_roles=["visitor", "admin"])(view_func)
def courses_supervisor_required(view_func):
    return role_required(allowed_roles=["courses_supervisor", "admin"])(view_func)
def accounts_supervisor_required(view_func):
    return role_required(allowed_roles=["accounts_supervisor", "admin"])(view_func)
def projects_archiver_required(view_func):
    return role_required(allowed_roles=["projects_archiver", "admin"])(view_func)
