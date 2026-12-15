from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name = "home"),
    path('add_recipe/', views.add_recipe, name = 'add_recipe')
]