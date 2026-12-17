from django.db import models
from django.forms.fields import CharField


# Create your models here.
class User(models.Model):
    name = models.CharField(max_length = 50)
    email = models.CharField(max_length = 50)
    password = models.CharField(max_length = 50)
    def __str__(self):
        return self.name

class Recipe(models.Model):
    food_img = models.ImageField(upload_to = "images/", blank = True, null = True)
    name_food = models.CharField(max_length = 20)
    description = models.TextField(max_length = 200)
    owner = models.ForeignKey(User, on_delete = models.CASCADE, blank = True, null = True, related_name = "recipes")
    def __str__(self):
        return self.name_food

class Ingredients(models.Model):
    UNITS = [
        ("g", "gram"),
        ("kg", "kilogram"),
        ("ml", "mililitr"),
        ("L", "litr"),
        ("szt", "sztuka"),
        ("sl", "łyżeczka"),
        ("ll", "łyżka")
    ]
    recipe = models.ForeignKey(Recipe, on_delete = models.CASCADE, related_name = "Ingredients")
    name_ingredient = models.CharField(max_length = 50)
    quantity = models.FloatField()
    unit = models.CharField(max_length = 10, choices = UNITS, default = "g")
    def __str__(self):
        return self.name_ingredient
