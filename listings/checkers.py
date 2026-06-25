from django.shortcuts import redirect
from django.contrib.auth.models import User

def require_frontend_user(view_func):
    def wrapper(request, *args, **kwargs):
        user_id = request.COOKIES.get("frontend_user")
        if not user_id:
            return redirect("/?login_error=Please login first")

        try:
            request.frontend_user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return redirect("/?login_error=Invalid user")

        return view_func(request, *args, **kwargs)
    return wrapper


def require_dashboard_user(view_func):
    def wrapper(request, *args, **kwargs):
        user_id = request.COOKIES.get("dashboard_user")
        if not user_id:
            return redirect("/dashboard/?login_error=Please login first")

        try:
            request.dashboard_user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return redirect("/dashboard/?login_error=Invalid user")

        return view_func(request, *args, **kwargs)
    return wrapper
