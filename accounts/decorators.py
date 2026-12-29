from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import User


def role_required(*allowed_roles):
    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user = request.user

            # A superuser must explicitly have access to an Admin-only view.
            if user.is_superuser and User.Role.ADMIN not in allowed_roles:
                raise PermissionDenied(
                    "Administrators cannot access Student or Organizer features."
                )

            # Every authenticated user must have an explicitly allowed role.
            if user.role not in allowed_roles:
                raise PermissionDenied(
                    "You do not have permission to access this page."
                )

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator
