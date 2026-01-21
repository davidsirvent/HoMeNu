from django.db import models

class Ingrediente(models.Model):
    """
    Ingredientes utilizados en las recetas
    """

    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre}"
