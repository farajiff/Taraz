from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class UserProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10)
    height = models.PositiveIntegerField()
    weight = models.FloatField()
    target_weight = models.FloatField()
    goal = models.CharField(max_length=10)
    activity = models.CharField(
        max_length=10,
        choices=[
            ('sedentary', 'کم‌تحرک'),
            ('light', 'فعالیت سبک'),
            ('moderate', 'فعالیت متوسط'),
            ('active', 'فعالیت زیاد'),
        ],
        default='sedentary'
    )
