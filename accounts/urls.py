from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('password-reset/', views.request_password_reset_view,
         name='password_reset_request'),
    path('reset/<str:token>/', views.reset_password_view,
         name='password_reset'),
]
