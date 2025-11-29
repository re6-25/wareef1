from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from . import views

app_name = "accounts"

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register_view, name="register"),
    path("activate/<uidb64>/<token>/", views.activate, name="activate"),
    path("resend-activation/", views.resend_activation, name="resend_activation"),
    path("auth_choice/", views.auth_choice, name="auth_choice"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile_view, name="profile"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
    path("settings/", views.account_settings, name="account_settings"),
    path("email/change/", views.request_email_change, name="request_email_change"),
    path("email/change/sent/", views.email_change_sent, name="email_change_sent"),
    path("email/change/confirmed/", views.email_change_confirmed, name="email_change_confirmed"),
    path(
        "password_change/",
        auth_views.PasswordChangeView.as_view(
            template_name="accounts/password_change.html"
        ),
        name="password_change",
    ),
    path(
        "password_change/done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="accounts/password_change_done.html"
        ),
        name="password_change_done",
    ),
    path(
        "password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="accounts/password_reset.html",
            success_url=reverse_lazy("accounts:password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="accounts/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset_confirm.html",
            success_url=reverse_lazy("accounts:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    path("my-projects/", views.my_projects, name="my_projects"),
    path("visitor/", views.visitor_home, name="visitor_home"),
    path("portfolio/", views.my_portfolio, name="my_portfolio"),
    path("works/add/", views.add_work, name="add_work"),
    path("wareefat/", views.wareefat_list, name="wareefat_list"),
    path("works/<int:pk>/edit/", views.edit_work, name="edit_work"),
    path("works/<int:pk>/delete/", views.delete_work, name="delete_work"),
    path("certificates/add/", views.add_certificate, name="add_certificate"),
    path("certificates/<int:pk>/edit/", views.edit_certificate, name="edit_certificate"),
    path("portfolio/<int:pk>/", views.portfolio_view, name="portfolio"),
    path("certificates/<int:pk>/delete/", views.delete_certificate, name="delete_certificate"),
]
