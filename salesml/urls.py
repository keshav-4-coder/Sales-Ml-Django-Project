from django.contrib import admin
from django.urls import path, include
from analytics import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/register/", views.register, name="register"),
    path("", views.dashboard, name="dashboard"),
    path("predict/", views.predict, name="predict"),
    path("history/", views.history, name="history"),
    path("about/", views.about, name="about"),
]
