"""
URL configuration for auth_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('UserRegister', views.UserRegister.as_view()),
    path('jwtlogin', TokenObtainPairView.as_view()), # for login
    path('refreshtoken', TokenRefreshView.as_view()), #for getting new access token
    path('JWTLogout', views.JWTLogout.as_view()),
    path('GetUser', views.GetUser.as_view()),
]
