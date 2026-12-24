from django.shortcuts import render,redirect
from users.models import UserProfile
from .forms import FoodEntryForm
from .models import FoodEntry

# Create your views here.

def check_profile(request):
    return UserProfile.objects.filter(user=request.user).exists()

def add_food(request, meal):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request):
        return redirect('profile')

    valid_meals = ['breakfast', 'lunch', 'dinner', 'snack']

    if meal not in valid_meals:
        return redirect('dashboard')

    if request.method == 'POST':
        form = FoodEntryForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data

            FoodEntry.objects.create(
                user=request.user,
                meal=meal,
                food_name=cd['food_name'],
                food_unit=cd['food_unit'],
                amount=cd['amount'],
                calories=cd['calories'],
                protein=cd['protein'],
                carbs=cd['carbs'],
                fat=cd['fat'],
            )

            return redirect('dashboard')

    else:
        form = FoodEntryForm()

    return render(request, 'add_food.html', {'form': form, 'is_edit': False})

def manage_food(request, food_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request):
        return redirect('profile')

    food = FoodEntry.objects.filter(
        id=food_id,
        user=request.user
    ).first()

    if not food:
        return redirect('dashboard')

    return render(request, 'manage_food.html', {'food': food})

def edit_food(request, food_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request):
        return redirect('profile')

    food = FoodEntry.objects.filter(
        id=food_id,
        user=request.user
    ).first()

    if not food:
        return redirect('dashboard')

    if request.method == 'POST':
        form = FoodEntryForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data

            food.food_name = cd['food_name']
            food.food_unit = cd['food_unit']
            food.amount = cd['amount']
            food.calories = cd['calories']
            food.protein = cd['protein']
            food.carbs = cd['carbs']
            food.fat = cd['fat']

            food.save()

            return redirect('dashboard')

    else:
        form = FoodEntryForm(initial={
            'food_name': food.food_name,
            'food_unit': food.food_unit,
            'amount': food.amount,
            'calories': food.calories,
            'protein': food.protein,
            'carbs': food.carbs,
            'fat': food.fat,
        })

    return render(request, 'add_food.html', {'form': form, 'is_edit': True})


def delete_food(request, food_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request):
        return redirect('profile')

    food = FoodEntry.objects.filter(
        id=food_id,
        user=request.user
    ).first()

    if not food:
        return redirect('dashboard')

    if request.method == 'POST':
        food.delete()

    return redirect('dashboard')