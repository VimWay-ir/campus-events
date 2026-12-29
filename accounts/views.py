from django.contrib.auth.views import LoginView
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import SignUpForm
from .models import User


class DashboardLoginView(LoginView):
    def get_success_url(self):
        return reverse("dashboard")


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

    if user.role == User.Role.ADMIN:
        template_name = "accounts/dashboard_admin.html"

    elif user.role == User.Role.ORGANIZER:
        template_name = "accounts/dashboard_organizer.html"

    else:
        template_name = "accounts/dashboard_student.html"

    return render(request, template_name)
