from django.db import models
from recetas.models import Receta

class Menu(models.Model):
    """
    Un menú relaciona una receta con un día del calendario.
    También establece que tipo de receta es para ese día en concreto (desayuno, comida, cena...).
    """

    calendario = models.ForeignKey('Calendario', on_delete=models.CASCADE, related_name='menus')
    receta = models.ForeignKey(Receta, on_delete=models.CASCADE, related_name='menus')
    tipo_receta = models.ForeignKey('TipoReceta', on_delete=models.CASCADE, related_name='menus')
    etiqueta_receta = models.ForeignKey('EtiquetaReceta', on_delete=models.CASCADE, related_name='menus', null=True, blank=True)
    fecha = models.DateField()

    class Meta:
        unique_together = ('calendario', 'receta', 'tipo_receta', 'etiqueta_receta', 'fecha')

    def __str__(self):
        etiqueta = f"- {self.etiqueta_receta.nombre}" if self.etiqueta_receta else ""
        return f"[({self.fecha}) {self.calendario.nombre}] {self.receta.nombre} ({self.tipo_receta.nombre} {etiqueta})"

