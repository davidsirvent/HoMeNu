from django.db import models
from django.core.exceptions import ValidationError
from accounts.models import User

class CalendariosUsuarios(models.Model):
    """
    Modelo intermedio para la relación muchos a muchos entre Calendarios y Usuarios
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

    def __str__(self):
        return f"{self.calendario.nombre} asignado a {self.usuario.nombre} [Activo: {self.activo} / Propietario: {self.propietario}]"

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()

        if not self.activo and self.por_defecto:
            raise ValidationError({
                'calendario': 'No se puede marcar como inactivo el calendario por defecto.'
            })
