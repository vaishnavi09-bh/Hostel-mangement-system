
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def home(request):
    user = request.user

    context = {
        "can_manage_students": (
            user.is_superuser
            or user.role in settings.STUDENT_MANAGER_ROLES
        ),

        "can_review_leave": (
            user.is_superuser
            or user.role in settings.LEAVE_APPROVER_ROLES
        ),

        "can_manage_complaints": (
            user.is_superuser
            or user.role in settings.COMPLAINT_MANAGER_ROLES
        ),

        "can_manage_notices": (
            user.is_superuser
            or user.role in ["warden", "principal"]
        ),

        "is_student": user.role == "student",
    }

    return render(request, "home.html", context)
