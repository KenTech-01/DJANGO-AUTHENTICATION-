from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

# Register view
def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )
            user.save()
            messages.success(request, "Registration successful! You can login now.")
            return redirect("login")

    return render(request, "register.html")


# Login view
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            # Redirect to next if exists, otherwise dashboard
            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)
            else:
                return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password!")

    return render(request, "login.html")


# Logout view
@login_required(login_url="login")
def logout_view(request):
    logout(request)
    return redirect("login")


# Dashboard view
@login_required(login_url="login")
def dashboard_view(request):
    return render(request, "dashboard.html", {"user": request.user})


# Home view (optional, can redirect to login or dashboard)
def home_view(request):
    return redirect("login")
