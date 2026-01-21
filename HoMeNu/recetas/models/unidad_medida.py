from django.db import models

class UnidadMedida(models.Model):
    """
    Unidades de medidas de ingredientes
    """

    nombre = models.CharField(max_length=50, unique=True)
    abreviatura = models.CharField(max_length=10, unique=True)

    class Meta:
        ordering = ['nombre']
        
    def __str__(self):
        return f"{self.nombre} ({self.abreviatura})"
