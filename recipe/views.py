from django.db import transaction
from django.shortcuts import render, redirect
from . import forms
from .models import Recipe


# Create your views here.
def home_page(request):
    return render(request, '../templates/home_page.html')

def add_recipe(request):
    if request.method == 'POST':
        form = forms.RecipeForm(request.POST, request.FILES)
        Recipe.owner = request.user
        ingredients = forms.IngredientsFormSet(request.POST, instance = form.instance, prefix = "ingredients")
        if form.is_valid() and ingredients.is_valid():
            with transaction.atomic():
                recipe = form.save()
                ingredients.instance = recipe
                ingredients.save()
            return redirect('home')
    else:
        form = forms.RecipeForm
        ingredients = forms.IngredientsFormSet(prefix = "ingredients")
    return render(request, '../templates/add_recipe.html', {"form": form, "ingredients": ingredients})

def list_recipe(request):
    recipes = Recipe.objects.all()##filter(owner = request.user)
    return render (request, '../templates/recipe_list.html', {"recipes": recipes})