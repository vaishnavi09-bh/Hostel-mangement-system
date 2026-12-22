from django.contrib.auth import logout
from django.views.decorators.http import require_POST
from django.contrib.auth.views import (
    LoginView,
    PasswordResetConfirmView,
    PasswordResetCompleteView,
)
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy


class CustomLoginView(LoginView):
    template_name = "login.html"

    def get_success_url(self):
        return reverse("home")


class CustomSetPasswordView(PasswordResetConfirmView):
    template_name = "registration/set_password.html"
    success_url = reverse_lazy("accounts:set_password_done")


class CustomSetPasswordCompleteView(PasswordResetCompleteView):
    template_name = "registration/set_password_done.html"


@require_POST
def logout_view(request):
    logout(request)
    return redirect("accounts:login")
