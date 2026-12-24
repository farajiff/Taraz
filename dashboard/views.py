
from django.shortcuts import render, redirect
from users.models import UserProfile
from nutrition.models import FoodEntry
from django.utils import timezone

from nutrition.calculations import (
    calculate_daily_calories,
    calculate_daily_protein,
    calculate_daily_fat,
    calculate_daily_carbs,
)


def calculate_meal_totals(today_meal_foods):

    calories = 0
    protein = 0
    carbs = 0
    fat = 0

    for food in today_meal_foods:
        calories += food.calories
        protein += food.protein
        carbs += food.carbs
        fat += food.fat

    return (
        round(calories),
        round(protein),
        round(carbs),
        round(fat,1)
    )

def home(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request.user):
        return redirect('profile')

    return render(request, 'home.html')

def check_profile(user):
    return UserProfile.objects.filter(user=user).exists()


def persian_digits(value):
    digits = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
    return str(value).translate(digits)


def dashboard(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if not check_profile(request.user):
        return redirect('profile')

    profile = UserProfile.objects.get(user=request.user)

    # هدف روزانه
    daily_calories_target = calculate_daily_calories(profile)
    daily_protein_target = calculate_daily_protein(profile)
    daily_carbs_target = calculate_daily_carbs(profile)
    daily_fat_target = calculate_daily_fat(profile)

    # غذاهای امروز
    today = timezone.localdate()
    today_foods = FoodEntry.objects.filter(
        user=request.user,
        created_at__date=today
    )

    today_breakfast_records = today_foods.filter(meal='breakfast')
    today_lunch_records = today_foods.filter(meal='lunch')
    today_dinner_records = today_foods.filter(meal='dinner')
    today_snack_records = today_foods.filter(meal='snack')

    # مجموع مواد مغذی هر وعده
    breakfast_totals_nutrition = calculate_meal_totals(today_breakfast_records)
    lunch_totals_nutrition = calculate_meal_totals(today_lunch_records)
    dinner_totals_nutrition = calculate_meal_totals(today_dinner_records)
    snack_totals_nutrition = calculate_meal_totals(today_snack_records)

    # مجموع مصرف روزانه
    today_total_calories = 0
    today_total_protein = 0
    today_total_carbs = 0
    today_total_fat = 0

    for food in today_foods:
        today_total_calories += food.calories
        today_total_protein += food.protein
        today_total_carbs += food.carbs
        today_total_fat += food.fat

    # باقی مانده روزانه
    remaining_calories = max(daily_calories_target - today_total_calories, 0)
    remaining_protein = max(daily_protein_target - today_total_protein, 0)
    remaining_carbs = max(daily_carbs_target - today_total_carbs, 0)
    remaining_fat = max(daily_fat_target - today_total_fat, 0)

    # درصد مصرف روزانه
    calories_percent = round(today_total_calories / daily_calories_target * 100)
    protein_percent = round(today_total_protein / daily_protein_target * 100)
    carbs_percent = round(today_total_carbs / daily_carbs_target * 100)
    fat_percent = round(today_total_fat / daily_fat_target * 100,1)

    for food in today_breakfast_records:
        food.amount = persian_digits(f"{food.amount:.1f}")
        food.calories = persian_digits(f"{food.calories:.0f}")
        food.protein = persian_digits(f"{food.protein:.0f}")
        food.carbs = persian_digits(f"{food.carbs:.0f}")
        food.fat = persian_digits(f"{food.fat:.1f}")

    for food in today_lunch_records:
        food.amount = persian_digits(f"{food.amount:.1f}")
        food.calories = persian_digits(f"{food.calories:.0f}")
        food.protein = persian_digits(f"{food.protein:.0f}")
        food.carbs = persian_digits(f"{food.carbs:.0f}")
        food.fat = persian_digits(f"{food.fat:.1f}")

    for food in today_dinner_records:
        food.amount = persian_digits(f"{food.amount:.1f}")
        food.calories = persian_digits(f"{food.calories:.0f}")
        food.protein = persian_digits(f"{food.protein:.0f}")
        food.carbs = persian_digits(f"{food.carbs:.0f}")
        food.fat = persian_digits(f"{food.fat:.1f}")

    for food in today_snack_records:
        food.amount = persian_digits(f"{food.amount:.1f}")
        food.calories = persian_digits(f"{food.calories:.0f}")
        food.protein = persian_digits(f"{food.protein:.0f}")
        food.carbs = persian_digits(f"{food.carbs:.0f}")
        food.fat = persian_digits(f"{food.fat:.1f}")


    context = {
        # هدف روزانه
        'daily_calories_target': persian_digits(daily_calories_target),
        'daily_protein_target': persian_digits(daily_protein_target),
        'daily_carbs_target': persian_digits(daily_carbs_target),
        'daily_fat_target': persian_digits(daily_fat_target),

        # مصرف روزانه
        'today_total_calories': persian_digits(round(today_total_calories)),
        'today_total_protein': persian_digits(round(today_total_protein)),
        'today_total_carbs': persian_digits(round(today_total_carbs)),
        'today_total_fat': persian_digits(round(today_total_fat,1)),

        # باقی مانده
        'remaining_calories': persian_digits(round(remaining_calories)),
        'remaining_protein': persian_digits(round(remaining_protein)),
        'remaining_carbs': persian_digits(round(remaining_carbs)),
        'remaining_fat': persian_digits(round(remaining_fat,1)),

        # مجموع مواد مغذی وعده ها
        'breakfast_totals_nutrition': (
            persian_digits(breakfast_totals_nutrition[0]),
            persian_digits(breakfast_totals_nutrition[1]),
            persian_digits(breakfast_totals_nutrition[2]),
            persian_digits(breakfast_totals_nutrition[3]),
            ),
        'lunch_totals_nutrition': (
            persian_digits(lunch_totals_nutrition[0]),
            persian_digits(lunch_totals_nutrition[1]),
            persian_digits(lunch_totals_nutrition[2]),
            persian_digits(lunch_totals_nutrition[3]),
        ),
        'dinner_totals_nutrition': (
            persian_digits(dinner_totals_nutrition[0]),
            persian_digits(dinner_totals_nutrition[1]),
            persian_digits(dinner_totals_nutrition[2]),
            persian_digits(dinner_totals_nutrition[3]),
        ),
        'snack_totals_nutrition': (
            persian_digits(snack_totals_nutrition[0]),
            persian_digits(snack_totals_nutrition[1]),
            persian_digits(snack_totals_nutrition[2]),
            persian_digits(snack_totals_nutrition[3]),
        ),
        # فهرست غذاهای هر وعده
        'today_breakfast_records': today_breakfast_records,
        'today_lunch_records': today_lunch_records,
        'today_dinner_records': today_dinner_records,
        'today_snack_records': today_snack_records,

        # درصد مصرف روزانه به فارسی برای نمایش
        'calories_percent_fa': persian_digits(calories_percent),
        'protein_percent_fa': persian_digits(protein_percent),
        'carbs_percent_fa': persian_digits(carbs_percent),
        'fat_percent_fa': persian_digits(fat_percent),

        # درصد مصرف روزانه برای محاسبه
        'calories_percent': calories_percent,
        'protein_percent': protein_percent,
        'carbs_percent': carbs_percent,
        'fat_percent': fat_percent,

    }

    return render(request, 'dashboard.html', context)
