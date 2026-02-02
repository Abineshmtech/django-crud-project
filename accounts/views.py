from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    error = ""
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')

        if not username or not password or not email:
            error = "All fields are required"

        elif User.objects.filter(username=username).exists():
            error = "Username already exists"

        else:
            User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            return redirect('login')

    return render(request, 'accounts/register.html', {'error': error})


def login_view(request):
    error = ""
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            error = "Invalid username or password"

    return render(request, 'accounts/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('home')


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


# -------- ADMIN LOGIC --------

def is_admin(user):
    return user.is_superuser


@login_required
def admin_denied(request):
    return render(request, 'accounts/admin_denied.html')


@user_passes_test(is_admin, login_url='admin_denied')
def admin_page(request):
    users = User.objects.all()
    return render(request, 'accounts/admin_page.html', {'users': users})


@user_passes_test(is_admin, login_url='admin_denied')
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('admin_page')

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from .serializers import UserSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_api(request):
    return Response({
        "message": f"Welcome {request.user.username}",
        "role": "Admin" if request.user.is_superuser else "User"
    })


@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_api(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)