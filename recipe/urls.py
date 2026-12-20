from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name = "main"),
    path('home/', views.home_page, name = "home"),
    path('add_recipe/', views.add_recipe, name = 'add_recipe'),
    path('list_recipe/', views.list_recipe, name = 'list_recipe'),
    path('detail_recipe/<int:recipe_id>/', views.details_recipe, name = 'details_recipe'),
    path('delete_recipe/<int:recipe_id>/', views.delete_recipe, name = 'delete_recipe'),
    path('edit_recipe/<int:recipe_id>/', views.edit_recipe, name = 'edit_recipe'),
    path('register_page/', views.register_site, name = 'register_page'),
    path('login_page/', views.login_page, name = 'login_page'),
    path('logout/', views.logout_page, name = 'logout_page')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)