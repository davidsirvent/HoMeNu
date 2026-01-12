from django.db import models
from django.core.exceptions import ValidationError

class IngredientesRecetas(models.Model):
    """
    Modelo intermedio para la relación muchos a muchos entre Receta e Ingrediente
    """

    receta = models.ForeignKey('Receta', on_delete=models.CASCADE, related_name='ingredientes')    
    ingrediente = models.ForeignKey('Ingrediente', on_delete=models.CASCADE, related_name='recetas')
    cantidad = models.FloatField()
    unidad_medida = models.ForeignKey('UnidadMedida', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('receta', 'ingrediente')


    def __str__(self):
        return f"{self.cantidad_formateada()} {self.unidad_medida.abreviatura} de {self.ingrediente.nombre} en {self.receta.nombre}"


    def cantidad_formateada(self):
        if self.cantidad.is_integer():
            return int(self.cantidad)
        return self.cantidad


    def resumen(self):
        return f"{self.cantidad_formateada()} {self.unidad_medida.abreviatura} de {self.ingrediente.nombre}"


    def clean(self):

        # No tocar relaciones si aún no están presentes
        if not self.receta_id or not self.ingrediente_id:
            return

        if IngredientesRecetas.objects.filter(
            receta_id=self.receta_id,
            ingrediente_id=self.ingrediente_id
        ).exclude(pk=self.pk).exists():
            raise ValidationError({
                'ingrediente': 'Este ingrediente ya existe en la receta.'
            })
