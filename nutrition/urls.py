from django.urls import path
from . import views

urlpatterns = [
    path('add_food/<str:meal>/', views.add_food, name='add_food'),
    path('manage_food/<int:food_id>/', views.manage_food, name='manage_food'),
    path('edit_food/<int:food_id>/', views.edit_food, name='edit_food'),
    path('delete_food/<int:food_id>/', views.delete_food, name='delete_food'),
]