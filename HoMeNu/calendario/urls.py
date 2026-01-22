from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_calendario, name = 'inicio_calendario'),
    path('tipos_receta/lista', views.lista_tipos_receta, name = 'lista_tipos_receta'),
    path('tipos_receta/crear', views.crear_tipo_receta, name = 'crear_tipo_receta'),
    path('tipo_receta/<int:pk>/editar/', views.editar_tipo_receta, name = 'editar_tipo_receta'),    
    path('tipo_receta/<int:pk>/borrar/', views.borrar_tipo_receta, name = 'borrar_tipo_receta'),
]
