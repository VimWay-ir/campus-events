from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import SignUpForm
from .models import User


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignUpForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form},
    )


@login_required
def dashboard(request):
    user = request.user

    # Superusers always receive the admin dashboard,
    # regardless of their custom application role.
    if user.is_superuser or user.role == User.Role.ADMIN:
        template_name = "accounts/dashboard_admin.html"

    elif user.role == User.Role.ORGANIZER:
        template_name = "accounts/dashboard_organizer.html"

    else:
        template_name = "accounts/dashboard_student.html"

    return render(request, template_name)
