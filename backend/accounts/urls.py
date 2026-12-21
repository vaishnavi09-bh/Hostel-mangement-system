
from django.urls import path
from .views import (
    CustomLoginView,
    logout_view,
    CustomSetPasswordView,
    CustomSetPasswordCompleteView,
)

app_name = "accounts"

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", logout_view, name="logout"),
    path(
        "set-password/<uidb64>/<token>/",
        CustomSetPasswordView.as_view(),
        name="set_password",
    ),
    path(
        "set-password/done/",
        CustomSetPasswordCompleteView.as_view(),
        name="set_password_done",
    ),
]
