from django.urls import path
from . import views

urlpatterns = [
    path('tipos_receta/lista', views.lista_tipos_receta, name = 'lista_tipos_receta'),
    path('tipos_receta/nuevo', views.crear_tipo_receta, name = 'crear_tipo_receta'),
]
