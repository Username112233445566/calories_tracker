from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(default=25)
    weight = models.FloatField(default=70)
    height = models.FloatField(default=170)
    gender = models.CharField(max_length=10, choices=[
        ('male', 'Мужской'),
        ('female', 'Женский')
    ], default='male')
    activity_level = models.FloatField(default=1.2, choices=[
        (1.2, 'Сидячий образ жизни'),
        (1.375, 'Легкая активность'),
        (1.55, 'Умеренная активность'),
    ])

    def calculate_daily_calories(self):
        """Рассчет дневной нормы калорий по формуле Миффлина-Сан Жеора"""
        if self.gender == 'male':
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        else:
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age - 161
        return int(bmr * self.activity_level)


class FoodEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    calories = models.IntegerField()
    date = models.DateField(auto_now_add=True)
    meal_type = models.CharField(max_length=20, choices=[
        ('breakfast', 'Завтрак'),
        ('lunch', 'Обед'),
        ('dinner', 'Ужин'),
        ('snack', 'Перекус')
    ], default='breakfast')

    def __str__(self):
        return f"{self.name} - {self.calories} ккал"


class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity = models.CharField(max_length=100)
    duration = models.IntegerField()
    calories_burned = models.IntegerField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.activity} - {self.calories_burned} ккал"


class Goal(models.Model):
    GOAL_TYPES = [
        ('lose', 'Похудение'),
        ('maintain', 'Поддержание веса'),
        ('gain', 'Набор массы'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    goal_type = models.CharField(max_length=20, choices=GOAL_TYPES, default='maintain')
    target_weight = models.FloatField()
    start_date = models.DateField(auto_now_add=True)
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def calculate_calorie_target(self, profile):
        """Расчет целевого потребления калорий на основе цели"""
        maintenance = profile.calculate_daily_calories()
        if self.goal_type == 'lose':
            return maintenance - 500
        elif self.goal_type == 'gain':
            return maintenance + 300
        return maintenance
    
    def __str__(self):
        return f"{self.user.username} - {self.get_goal_type_display()}"