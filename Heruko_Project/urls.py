from django.contrib import admin
from django.urls import path
from User_Login import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signupPage, name='signup'),
    path('login/', views.loginPage, name='login'),
    path('success/', views.successPage, name='success'),
]
