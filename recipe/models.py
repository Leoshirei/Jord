from django.db import models
from django.forms.fields import CharField


# Create your models here.
class User(models.Model):
    name = models.CharField(max_length = 50)
    email = models.CharField(max_length = 50)
    password = models.CharField(max_length = 50)

class Recipe(models.Model):
    food_img = models.ImageField
    name_food = models.CharField(max_length = 20)
    ingredients = {'name': 'name_ingredient', 'weight': 'weight'}
    #ingredient = models.CharField(ingredients)
