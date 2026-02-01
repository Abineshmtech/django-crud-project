from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test

# Home page
def home(request):
    return render(request, 'accounts/home.html')

# Register new user (Create)
def register(request):
    error = ""
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        if User.objects.filter(username=username).exists():
            error = "Username already exists"
        else:
            User.objects.create_user(username=username, password=password, email=email)
            return redirect('login')

    return render(request, 'accounts/register.html', {'error': error})

# Login view
def login_view(request):
    error = ""
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            # Admin vs User
            if user.is_superuser:
                return redirect('admin_page')
            else:
                return redirect('dashboard')
        else:
            error = "Invalid username or password"

    return render(request, 'accounts/login.html', {'error': error})

# Logout
def logout_view(request):
    logout(request)
    return redirect('home')

# Dashboard (Read)
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

# Update profile
@login_required
def profile(request):
    user = request.user
    message = ""
    if request.method == "POST":
        user.username = request.POST['username']
        user.email = request.POST['email']
        user.save()
        message = "Profile updated successfully"
    return render(request, 'accounts/profile.html', {'user': user, 'message': message})

# Check admin
def is_admin(user):
    return user.is_superuser

# Admin dashboard (Read all users)
@user_passes_test(is_admin, login_url='login')
def admin_page(request):
    users = User.objects.all()
    return render(request, 'accounts/admin_page.html', {'users': users})

# Delete user
@user_passes_test(is_admin, login_url='login')
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('admin_page')