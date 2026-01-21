from django.db import models
from tinymce.models import HTMLField

class Receta(models.Model):
    """
    Recetas culinarias
    """

    nombre = models.CharField(max_length=200, unique=True)
    descripcion = models.TextField()
    tiempo_preparacion = models.PositiveIntegerField(help_text="Tiempo en minutos")
    comensales = models.PositiveIntegerField(default=4)    
    instrucciones = HTMLField()

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre
