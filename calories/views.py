from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import date, timedelta
from django.db.models import Sum
from .models import FoodEntry, Workout, UserProfile, Goal
from .utils import get_today_summary
from .forms import FoodEntryForm, WorkoutForm, UserProfileForm, UserRegisterForm, GoalForm

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'calories/home.html')

@login_required
def dashboard(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    try:
        goal = Goal.objects.get(user=request.user, is_active=True)
    except Goal.DoesNotExist:
        goal = None
    
    today_summary = get_today_summary(request.user)
    food_entries = FoodEntry.objects.filter(user=request.user).order_by('-date')[:5]
    workouts = Workout.objects.filter(user=request.user).order_by('-date')[:5]
    
    context = {
        'profile': profile,
        'goal': goal,
        'today_summary': today_summary,
        'food_entries': food_entries,
        'workouts': workouts,
        'daily_goal': profile.calculate_daily_calories(),
    }
    return render(request, 'calories/dashboard.html', context)

@login_required
def add_food(request):
    if request.method == 'POST':
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            food_entry = form.save(commit=False)
            food_entry.user = request.user
            food_entry.save()
            messages.success(request, 'Прием пищи добавлен!')
            return redirect('dashboard')
    else:
        form = FoodEntryForm()
    return render(request, 'calories/add_food.html', {'form': form})

@login_required
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            messages.success(request, 'Тренировка добавлена!')
            return redirect('dashboard')
    else:
        form = WorkoutForm()
    return render(request, 'calories/add_workout.html', {'form': form})

@login_required
def profile_view(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль обновлен!')
            return redirect('dashboard')
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'calories/profile.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            from django.contrib.auth import login
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'calories/register.html', {'form': form})

@login_required
def analytics_view(request):
    return render(request, 'calories/analytics.html')

@login_required
def analytics_view(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    
    dates = []
    calories_consumed = []
    calories_burned = []
    
    for i in range(7):
        day = date.today() - timedelta(days=i)
        dates.append(day.strftime('%d.%m'))
        
        food_calories = FoodEntry.objects.filter(
            user=request.user, 
            date=day
        ).aggregate(Sum('calories'))['calories__sum'] or 0
        
        workout_calories = Workout.objects.filter(
            user=request.user, 
            date=day
        ).aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
        
        calories_consumed.append(food_calories)
        calories_burned.append(workout_calories)
    
    meal_distribution = {
        'breakfast': FoodEntry.objects.filter(
            user=request.user, 
            meal_type='breakfast'
        ).count(),
        'lunch': FoodEntry.objects.filter(
            user=request.user, 
            meal_type='lunch'
        ).count(),
        'dinner': FoodEntry.objects.filter(
            user=request.user, 
            meal_type='dinner'
        ).count(),
        'snack': FoodEntry.objects.filter(
            user=request.user, 
            meal_type='snack'
        ).count(),
    }
    
    context = {
        'dates': list(reversed(dates)),
        'calories_consumed': list(reversed(calories_consumed)),
        'calories_burned': list(reversed(calories_burned)),
        'meal_distribution': meal_distribution,
        'profile': profile,
    }
    
    return render(request, 'calories/analytics.html', context)

@login_required
def goal_view(request):
    try:
        goal = Goal.objects.get(user=request.user, is_active=True)
    except Goal.DoesNotExist:
        goal = None
    
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.is_active = True
            goal.save()
            messages.success(request, 'Цель обновлена!')
            return redirect('dashboard')
    else:
        form = GoalForm(instance=goal)
    
    return render(request, 'calories/goal.html', {'form': form, 'goal': goal})