from django.db import transaction
from django.db.models import Model
from django.shortcuts import render, redirect, get_object_or_404
from . import forms
from .models import Recipe, Ingredients
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, login_not_required


# Create your views here.

#LOGIN AND REGISTER VIEWS

def register_site(request):
    if request.method == 'POST':
        form = forms.RegisterForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            login(request, new_user)
            return redirect('home')
    else:
        form = forms.RegisterForm
    return render(request, '../templates/register_page.html', {"form": form})

def login_page(request):
    if request.method == 'POST':
        form = forms.LoginForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = forms.LoginForm(request)
        return render(request, '../templates/login_page.html', {"form": form})

def logout_page(request):
    logout(request)
    return redirect('main')

# END LOGIN AND REGISTER

@login_not_required
def main_page(request):
    return render(request, '../templates/main.html')
@login_required
def home_page(request):
    username = request.user.username
    return render(request, '../templates/home_page.html', {"username": username})

@login_required
def add_recipe(request):
    if request.method == 'POST':
        form = forms.RecipeForm(request.POST, request.FILES)
        ingredients = forms.IngredientsFormSet(request.POST, instance = form.instance, prefix = "ingredients")
        if form.is_valid() and ingredients.is_valid():
            with transaction.atomic():
                recipe = form.save(commit = False)
                recipe.owner = request.user
                recipe.save()
                ingredients.instance = recipe
                ingredients.save()
            return redirect('list_recipe')
    else:
        form = forms.RecipeForm
        ingredients = forms.IngredientsFormSet(prefix = "ingredients")
    return render(request, '../templates/add_recipe.html', {"form": form, "ingredients": ingredients})

@login_required
def list_recipe(request):
    recipes = Recipe.objects.filter(owner = request.user)
    return render (request, '../templates/recipe_list.html', {"recipes": recipes})

@login_required
def details_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe.objects.filter(owner = request.user), id = recipe_id)
    ingredients = recipe.ingredients.all()
    return render(request, '../templates/detail_recipe.html', {'recipe': recipe, 'ingredients': ingredients})

@login_required
def delete_recipe(request, recipe_id):
    if request.method == 'POST':
        recipe = get_object_or_404(Recipe.objects.filter(owner = request.user), id = recipe_id)
        recipe.delete()
        return redirect('list_recipe')
    return redirect('list_recipe')

@login_required
def edit_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe.objects.filter(owner=request.user), id=recipe_id)
    if request.method == 'POST':
        form = forms.RecipeForm(request.POST, request.FILES, instance = recipe)
        ingredients = forms.IngredientsFormSet(request.POST, instance=form.instance, prefix="ingredients")
        if form.is_valid() and ingredients.is_valid():
            with transaction.atomic():
                form.save()
                ingredients.instance = recipe
                ingredients.save()
            return redirect('list_recipe')
    else:
        form = forms.RecipeForm(instance = recipe)
        ingredients = forms.IngredientsFormSet(instance = recipe, prefix = "ingredients")
    return render(request, '../templates/edit_recipe.html', {'form': form, 'ingredients': ingredients})