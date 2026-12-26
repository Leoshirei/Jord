from django.db import models
from django.forms.fields import CharField
from django.contrib.auth.models import User


# Create your models here.

class Recipe(models.Model):
    food_img = models.ImageField(upload_to = "images/", blank = True, null = True)
    name_food = models.CharField(max_length = 100)
    description = models.TextField(max_length = 2000)
    owner = models.ForeignKey(User, on_delete = models.CASCADE, blank = True, null = True, related_name = "recipes")
    def __str__(self):
        return self.name_food

class Ingredients(models.Model):
    UNITS = [
        ("g", "gram"),
        ("kg", "kilogram"),
        ("ml", "mililitr"),
        ("L", "litr"),
        ("c", "cups"),
        ("p", "piece"),
        ("tsp", "tea spoon"),
        ("tbsp", "table spoon")
    ]
    recipe = models.ForeignKey(Recipe, on_delete = models.CASCADE, related_name = "ingredients")
    name_ingredient = models.CharField(max_length = 50)
    quantity = models.FloatField()
    unit = models.CharField(max_length = 20, choices = UNITS, default = "g")
    def __str__(self):
        return self.name_ingredient
