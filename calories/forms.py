from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile, FoodEntry, Workout, Goal

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    age = forms.IntegerField(required=True, min_value=1, max_value=120)
    weight = forms.FloatField(required=True, min_value=30, max_value=300)
    height = forms.FloatField(required=True, min_value=50, max_value=250)
    gender = forms.ChoiceField(choices=[('male', 'Мужской'), ('female', 'Женский')], required=True)
    activity_level = forms.ChoiceField(choices=[
        (1.2, 'Сидячий образ жизни'),
        (1.375, 'Легкая активность'),
        (1.55, 'Умеренная активность'),
    ], required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 
                 'age', 'weight', 'height', 'gender', 'activity_level']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Создаем профиль с дополнительными полями
            UserProfile.objects.create(
                user=user,
                age=self.cleaned_data['age'],
                weight=self.cleaned_data['weight'],
                height=self.cleaned_data['height'],
                gender=self.cleaned_data['gender'],
                activity_level=float(self.cleaned_data['activity_level'])
            )
        return user

class FoodEntryForm(forms.ModelForm):
    class Meta:
        model = FoodEntry
        fields = ['name', 'calories', 'meal_type']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название блюда'}),
            'calories': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Калории'}),
            'meal_type': forms.Select(attrs={'class': 'form-control'}),
        }

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['activity', 'duration', 'calories_burned']
        widgets = {
            'activity': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Вид активности'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Длительность (мин)'}),
            'calories_burned': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Сожжено калорий'}),
        }

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['age', 'weight', 'height', 'gender', 'activity_level']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control'}),
            'height': forms.NumberInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'activity_level': forms.Select(attrs={'class': 'form-control'}),
        }

class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['goal_type', 'target_weight']
        widgets = {
            'goal_type': forms.Select(attrs={'class': 'form-control'}),
            'target_weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Целевой вес'}),
        }