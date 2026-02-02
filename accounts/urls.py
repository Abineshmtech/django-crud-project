from django.urls import path
from . import views
from . import api_views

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
    path('api/dashboard/', views.dashboard_api),
    path('api/admin/', views.admin_api),
    path('api/create-user/', api_views.create_user_api),
    path('api/update-user/', api_views.update_user_api),
    path('api/delete-user/<int:user_id>/', api_views.delete_user_api),
    path('api/admin/', views.admin_api),
]