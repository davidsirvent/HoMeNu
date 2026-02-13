from django.db import models
from django.core.exceptions import ValidationError

class Calendario(models.Model):
    """
    El calendario representa un conjunto de menús separados por días.
    """

    nombre = models.CharField(max_length=200, unique=True)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} ({self.fecha_inicio} - {self.fecha_fin})"


    def clean(self):
        super().clean()

        if self.fecha_fin < self.fecha_inicio:
            raise ValidationError({
                'fecha_fin': 'La fecha de fin debe ser igual o posterior a la fecha de inicio.'
            })
