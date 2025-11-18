from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect

def custom_logout(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('home')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('calories/', include('calories.urls')),
    
    # Маршруты для аутентификации
    path('login/', auth_views.LoginView.as_view(template_name='calories/login.html'), name='login'),
    path('logout/', custom_logout, name='logout'),  # Используем кастомную функцию
    
    path('', RedirectView.as_view(url='/calories/')),
]