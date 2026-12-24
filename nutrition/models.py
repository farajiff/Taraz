from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class FoodEntry(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    meal = models.CharField(max_length=20,
                            choices=[
        ('breakfast', 'صبحانه'),
        ('lunch', 'ناهار'),
        ('dinner', 'شام'),
        ('snack', 'میان‌وعده'),
    ])

    food_name = models.CharField(max_length=100)

    food_unit = models.CharField(
        max_length=20,
        choices=[
        ('gram', 'گرم'),
        ('number', 'عدد'),
        ('cup', 'پیمانه'),
        ('glass', 'لیوان'),
        ('tablespoon', 'قاشق غذاخوری'),
        ('teaspoon', 'قاشق چای‌خوری'),
    ])

    amount = models.DecimalField(max_digits=8, decimal_places=2)
    calories = models.DecimalField(max_digits=8, decimal_places=2)
    protein = models.DecimalField(max_digits=7, decimal_places=2)
    carbs = models.DecimalField(max_digits=7, decimal_places=2)
    fat = models.DecimalField(max_digits=7, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.food_name

