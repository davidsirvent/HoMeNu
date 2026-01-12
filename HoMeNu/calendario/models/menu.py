from django.db import models
from recetas.models import Receta

class Menu(models.Model):
    """
    Un menú relaciona una receta con un día del calendario.
    También establece que tipo de receta es para ese día en concreto (desayuno, comida, cena...).
    """

    receta = models.ForeignKey(Receta, on_delete=models.CASCADE, related_name='menus')
    tipo_receta = models.ForeignKey('TipoReceta', on_delete=models.CASCADE, related_name='menus')
    fecha = models.DateField()

    class Meta:
        unique_together = ('receta', 'tipo_receta', 'fecha')

    def __str__(self):
        return f"[{self.fecha}] {self.receta.nombre} ({self.tipo_receta.nombre})"
