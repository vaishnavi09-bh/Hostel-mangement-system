from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("ai-detection/", include("ai_detection.urls")),
    path("", include("core.urls")),
]