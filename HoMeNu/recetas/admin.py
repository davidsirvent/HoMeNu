from django.contrib import admin
from .models import UnidadMedida, Ingrediente, Receta, IngredientesRecetas

admin.site.register(UnidadMedida)
admin.site.register(Ingrediente)
admin.site.register(Receta)
admin.site.register(IngredientesRecetas)

