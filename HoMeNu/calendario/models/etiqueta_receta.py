from django.db import models

class EtiquetaReceta(models.Model):
    """
    El tipo de receta establece la clasificacion de cada receta dentro de una tipo o categoría.
    Por ejemplo, "primer plato", "segundo plato" y "postre".
    Y el orden a la hora de mostrarse en la interfaz dentro de una determinada categoría ("desayuno", "comida", ...)
    """

    nombre = models.CharField(max_length=200, unique=True)
    orden = models.IntegerField(default=0)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"{self.nombre} (Orden: {self.orden})"

