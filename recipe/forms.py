from django import forms
from django.forms import inlineformset_factory
from .models import Recipe, Ingredients
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# LOGIN AND REGISTER

class RegisterForm(UserCreationForm):
    pass

class LoginForm(AuthenticationForm):
    pass


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ["food_img", "name_food", "description"]
class IngredientsForm(forms.ModelForm):
    class Meta:
        model = Ingredients
        fields = ["name_ingredient", "quantity","unit"]

IngredientsFormSet = inlineformset_factory(
    Recipe,
    Ingredients,
    fields = ["name_ingredient", "quantity","unit"],
    extra = 1,
    can_delete = False
)