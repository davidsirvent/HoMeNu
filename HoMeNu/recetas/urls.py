from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_recetas, name = 'inicio_recetas'),
    path('unidad/lista/', views.lista_unidades, name = 'lista_unidades'),
    path('unidad/crear/', views.crear_unidad, name = 'crear_unidad'),
    path('unidad/<int:pk>/editar/', views.editar_unidad, name = 'editar_unidad'),
    path('unidad/<int:pk>/borrar/', views.borrar_unidad, name = 'borrar_unidad'),
    path('ingrediente/lista/', views.lista_ingredientes, name = 'lista_ingredientes'),
    path('ingrediente/crear/', views.crear_ingrediente, name = 'crear_ingrediente'),
    path('ingrediente/<int:pk>/editar/', views.editar_ingrediente, name = 'editar_ingrediente'),
    path('ingrediente/<int:pk>/borrar/', views.borrar_ingrediente, name = 'borrar_ingrediente'),
    path('receta/lista/', views.lista_recetas, name = 'lista_recetas'),
    path('receta/crear/', views.crear_receta, name = 'crear_receta'),
    path('receta/<int:pk>/editar/', views.editar_receta, name = 'editar_receta'),
    path('receta/<int:pk>/borrar/', views.borrar_receta, name = 'borrar_receta'),
    path('receta/<int:receta_pk>/<int:ingrediente_pk>/borrar/', views.borrar_relacion_ingrediente, name = 'borrar_relacion_ingrediente'),
    path('receta/<int:receta_pk>/incluir/', views.crear_relacion_ingrediente, name = 'crear_relacion_ingrediente'),
]
