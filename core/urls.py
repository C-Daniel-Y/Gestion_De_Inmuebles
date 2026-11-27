"""URL configuration for Gestión de Inmuebles."""

from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include

from inmuebles_app import views

urlpatterns = [
    path('gestion/', include('inmuebles_app.web_urls')),
    path('cuenta/entrar/', LoginView.as_view(template_name='gestion/login.html'), name='login'),
    path('cuenta/salir/', LogoutView.as_view(), name='logout'),
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('404/', views.not_found, name='not_found'),
    path('inmuebles_app/', include('inmuebles_app.urls')),
]

handler404 = 'inmuebles_app.views.not_found'
