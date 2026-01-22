from django.db import models

class TipoReceta(models.Model):
    """
    El tipo de receta establece la clasificacion de cada receta (desayuno, almuezo, comida, merienda, ...)
    y el orden a la hora de mostrarse en la interfaz
    """

    nombre = models.CharField(max_length=200, unique=True)
    orden = models.IntegerField(default=0)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} (Orden: {self.orden})"
