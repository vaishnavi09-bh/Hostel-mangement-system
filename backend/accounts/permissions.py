
from functools import wraps

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def roles_required(*roles):
    """Allow only logged-in users with the specified roles."""

    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.is_superuser or request.user.role in roles:
                return view_func(request, *args, **kwargs)

            raise PermissionDenied

        return wrapper

    return decorator


def student_required(view_func):
    @roles_required("student")
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not hasattr(request.user, "student_profile"):
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


def leave_approver_required(view_func):
    return roles_required(*settings.LEAVE_APPROVER_ROLES)(view_func)


def complaint_manager_required(view_func):
    return roles_required(*settings.COMPLAINT_MANAGER_ROLES)(view_func)


def student_manager_required(view_func):
    return roles_required(*settings.STUDENT_MANAGER_ROLES)(view_func)
