from django.contrib import admin
from django.urls import path
from .views import index, game

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('game/', game, name='game'),
]
