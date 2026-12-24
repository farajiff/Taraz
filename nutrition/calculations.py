
def calculate_bmr(user_profile):
    if user_profile.gender == 'male':
        bmr = (
            10 * user_profile.weight
            + 6.25 * user_profile.height
            - 5 * user_profile.age
            + 5
        )
    else:
        bmr = (
            10 * user_profile.weight
            + 6.25 * user_profile.height
            - 5 * user_profile.age
            - 161
        )

    return round(bmr)

def calculate_tdee(user_profile):
    bmr = calculate_bmr(user_profile)

    activity_factors = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'active': 1.725,
    }

    activity_factor = activity_factors[user_profile.activity]

    tdee = bmr * activity_factor

    return round(tdee)

def calculate_daily_calories(user_profile):
    tdee = calculate_tdee(user_profile)

    if user_profile.goal == 'lose':
        calories = tdee * 0.85
    elif user_profile.goal == 'gain':
        calories = tdee * 1.07
    else:
        calories = tdee

    return round(calories)

def calculate_daily_protein(user_profile):
    if user_profile.goal == 'maintain':
        protein = user_profile.target_weight * 1.6
    else:
        protein = user_profile.target_weight * 1.8

    return round(protein)

def calculate_daily_fat(user_profile):
    calories = calculate_daily_calories(user_profile)

    fat_calories = calories * 0.25
    fat = fat_calories / 9

    return round(fat)

def calculate_daily_carbs(user_profile):
    calories = calculate_daily_calories(user_profile)
    protein = calculate_daily_protein(user_profile)
    fat = calculate_daily_fat(user_profile)

    remaining_calories = (
        calories
        - (protein * 4)
        - (fat * 9)
    )

    carbs = remaining_calories / 4

    return round(carbs)