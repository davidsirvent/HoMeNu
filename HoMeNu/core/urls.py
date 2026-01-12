from django.urls import path
from . import views

urlpatterns = [
    path('plantilla/', views.plantilla, name = 'plantilla'),
    path('', views.inicio, name = 'inicio'),
]
