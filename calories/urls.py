from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('home/', views.home, name='home'),
    path('add_food/', views.add_food, name='add_food'),
    path('add_workout/', views.add_workout, name='add_workout'),
    path('profile/', views.profile_view, name='profile'),
    path('register/', views.register, name='register'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('goal/', views.goal_view, name='goal'),
]