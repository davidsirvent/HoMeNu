from django.db import models
from django.core.exceptions import ValidationError
from accounts.models import User

class CalendariosUsuarios(models.Model):
    """
    Modelo intermedio para la relación muchos a muchos entre Calendarios e Ingredientes
    """

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calendarios')
    calendario = models.ForeignKey('Calendario', on_delete=models.CASCADE, related_name='usuarios')
    activo = models.BooleanField(default=True)
    propietario = models.BooleanField(default=False)
    solo_lectura = models.BooleanField(default=True)
    administrado = models.BooleanField(default=False)
    por_defecto = models.BooleanField(default=False)

    class Meta:
        unique_together = ('usuario', 'calendario')

'''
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
'''
