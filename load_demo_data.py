import os
import django
from datetime import date, timedelta
import random

# Настраиваем Django окружение
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from calories.models import UserProfile, FoodEntry, Workout, Goal

def create_demo_data():
    print("Создание демо-данных...")
    
    # Создаем демо-пользователя если его нет
    demo_user, created = User.objects.get_or_create(
        username='demo',
        defaults={
            'email': 'demo@example.com',
            'first_name': 'Демо',
            'last_name': 'Пользователь'
        }
    )
    if created:
        demo_user.set_password('demopassword123')
        demo_user.save()
        print("Создан демо-пользователь: demo/demopassword123")
    
    # Создаем/обновляем профиль
    profile, created = UserProfile.objects.get_or_create(
        user=demo_user,
        defaults={
            'age': 30,
            'weight': 75,
            'height': 180,
            'gender': 'male',
            'activity_level': 1.55
        }
    )
    
    # Создаем цель
    goal, created = Goal.objects.get_or_create(
        user=demo_user,
        defaults={
            'goal_type': 'lose',
            'target_weight': 70,
            'is_active': True
        }
    )
    
    # Данные для демо-записей
    food_items = [
        {'name': 'Овсяная каша', 'calories': 150, 'meal_type': 'breakfast'},
        {'name': 'Куриная грудка', 'calories': 165, 'meal_type': 'lunch'},
        {'name': 'Рис отварной', 'calories': 200, 'meal_type': 'lunch'},
        {'name': 'Салат овощной', 'calories': 80, 'meal_type': 'dinner'},
        {'name': 'Яблоко', 'calories': 52, 'meal_type': 'snack'},
        {'name': 'Йогурт греческий', 'calories': 120, 'meal_type': 'snack'},
        {'name': 'Яичница', 'calories': 180, 'meal_type': 'breakfast'},
        {'name': 'Гречневая каша', 'calories': 120, 'meal_type': 'lunch'},
        {'name': 'Рыба на пару', 'calories': 140, 'meal_type': 'dinner'},
        {'name': 'Творог', 'calories': 160, 'meal_type': 'snack'},
    ]
    
    workout_activities = [
        {'activity': 'Бег', 'calories_per_min': 10},
        {'activity': 'Ходьба', 'calories_per_min': 5},
        {'activity': 'Велосипед', 'calories_per_min': 8},
        {'activity': 'Плавание', 'calories_per_min': 11},
        {'activity': 'Силовая тренировка', 'calories_per_min': 7},
        {'activity': 'Йога', 'calories_per_min': 4},
    ]
    
    # Удаляем старые демо-данные если есть
    FoodEntry.objects.filter(user=demo_user).delete()
    Workout.objects.filter(user=demo_user).delete()
    
    # Создаем записи за последние 7 дней
    today = date.today()
    
    for days_ago in range(7):
        current_date = today - timedelta(days=days_ago)
        
        # Создаем 2-4 приема пищи в день
        meals_today = random.sample(food_items, random.randint(2, 4))
        for meal in meals_today:
            FoodEntry.objects.create(
                user=demo_user,
                name=meal['name'],
                calories=meal['calories'],
                meal_type=meal['meal_type'],
                date=current_date
            )
        
        # Создаем 0-2 тренировки в день (иногда пропускаем)
        if random.random() > 0.3:  # 70% chance of workout
            workouts_today = random.sample(workout_activities, random.randint(1, 2))
            for workout in workouts_today:
                duration = random.randint(20, 60)
                calories_burned = duration * workout['calories_per_min']
                
                Workout.objects.create(
                    user=demo_user,
                    activity=workout['activity'],
                    duration=duration,
                    calories_burned=calories_burned,
                    date=current_date
                )
    
    # Статистика
    food_count = FoodEntry.objects.filter(user=demo_user).count()
    workout_count = Workout.objects.filter(user=demo_user).count()
    
    print(f"Создано демо-данных:")
    print(f"- Приемов пищи: {food_count}")
    print(f"- Тренировок: {workout_count}")
    print(f"- Период: последние 7 дней")
    print("\nДля входа используйте:")
    print("Логин: demo")
    print("Пароль: demopassword123")

if __name__ == '__main__':
    create_demo_data()