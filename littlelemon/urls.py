from django.contrib import admin
from django.urls import path, include
from restaurant.views import home

urlpatterns = [
    path('admin/', admin.site.urls),

    # Static HTML home page served by Django
    path('', home, name='home'),

    # Menu and booking API
    path('restaurant/', include('restaurant.urls')),

    # Djoser: user registration, login, logout, password reset, etc.
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),  # token login/logout
]
