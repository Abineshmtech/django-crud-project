from django.urls import path
from . import views

urlpatterns = [
    path( '', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('admin-page/', views.admin_page, name='admin_page'),
    path('admin-denied/', views.admin_denied, name='admin_denied'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
]