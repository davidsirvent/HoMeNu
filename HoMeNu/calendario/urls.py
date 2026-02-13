from django.urls import path, register_converter
from core.converters import DateConverter
from . import views

register_converter(DateConverter, "date")

urlpatterns = [
    path('', views.inicio_calendario, name = 'inicio_calendario'),
    path('calendario/crear/', views.crear_calendario, name = 'crear_calendario'),
    path('calendario/lista/', views.lista_calendarios, name = 'lista_calendarios'),
    path('calendario/<int:pk>/editar/', views.editar_calendario, name = 'editar_calendario'),
    path('calendario/<int:pk>/borrar/', views.borrar_calendario, name = 'borrar_calendario'),
    path('menu/<int:menu_pk>/borrar/', views.borrar_menu, name = 'borrar_menu'),
    path('menu/<int:menu_pk>/editar/', views.editar_menu, name = 'editar_menu'),
    path('menu/<int:calendario_pk>/<date:fecha>/incluir/', views.crear_menu, name = 'crear_menu'),
    path('menu_hoy/', views.menu_hoy, name = 'menu_hoy'),
    path('menu_diario/<date:fecha>/', views.menu_diario, name = 'menu_diario'),
    path('tipo_receta/lista/', views.lista_tipos_receta, name = 'lista_tipos_receta'),
    path('tipo_receta/crear/', views.crear_tipo_receta, name = 'crear_tipo_receta'),
    path('tipo_receta/<int:pk>/editar/', views.editar_tipo_receta, name = 'editar_tipo_receta'),
    path('tipo_receta/<int:pk>/borrar/', views.borrar_tipo_receta, name = 'borrar_tipo_receta'),
    path('tipo_receta/<int:pk>/orden/', views.modificar_orden_tipo_receta, name = 'modificar_orden_tipo_receta'),
    path('etiqueta_receta/lista/', views.lista_etiquetas_receta, name = 'lista_etiquetas_receta'),
    path('etiqueta_receta/crear/', views.crear_etiqueta_receta, name = 'crear_etiqueta_receta'),
    path('etiqueta_receta/<int:pk>/editar/', views.editar_etiqueta_receta, name = 'editar_etiqueta_receta'),
    path('etiqueta_receta/<int:pk>/borrar/', views.borrar_etiqueta_receta, name = 'borrar_etiqueta_receta'),
    path('etiqueta_receta/<int:pk>/orden/', views.modificar_orden_etiqueta_receta, name = 'modificar_orden_etiqueta_receta'),
]
