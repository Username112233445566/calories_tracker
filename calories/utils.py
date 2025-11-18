from django.utils import timezone
from .models import FoodEntry, Workout

def get_today_summary(user):
    """Получить сводку за сегодня"""
    today = timezone.now().date()
    
    food_entries = FoodEntry.objects.filter(user=user, date=today)
    workouts = Workout.objects.filter(user=user, date=today)
    
    total_calories = sum(entry.calories for entry in food_entries)
    total_burned = sum(workout.calories_burned for workout in workouts)
    
    return {
        'total_calories': total_calories,
        'total_burned': total_burned,
        'balance': total_calories - total_burned,
        'food_count': food_entries.count(),
        'workout_count': workouts.count(),
    }

def get_recommendations(user, today_summary):
    """Персонализированные рекомендации"""
    profile = UserProfile.objects.get(user=user)
    daily_goal = profile.calculate_daily_calories()
    balance = today_summary['balance']
    
    recommendations = []
    
    if balance > daily_goal + 200:
        recommendations.append("⚠️ Вы превысили дневную норму калорий")
    elif balance < daily_goal - 300:
        recommendations.append("💪 Вы хорошо уложились в норму калорий")
    
    if today_summary['workout_count'] == 0:
        recommendations.append("🏃‍♂️ Не забудьте про тренировку сегодня!")
    
    return recommendations