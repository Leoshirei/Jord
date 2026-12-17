from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name = "home"),
    path('add_recipe/', views.add_recipe, name = 'add_recipe'),
    path('list_recipe/', views.list_recipe, name = 'list_recipe')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)