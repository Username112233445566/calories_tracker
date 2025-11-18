from django.contrib import admin
from .models import UserProfile, FoodEntry, Workout, Goal

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'weight', 'height', 'gender']

@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'calories', 'meal_type', 'date']

@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['user', 'activity', 'duration', 'calories_burned', 'date']

@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ['user', 'goal_type', 'target_weight', 'start_date', 'is_active']