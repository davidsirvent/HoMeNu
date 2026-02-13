from django import forms
from core.forms import BaseModelForm
from ..models import Calendario

class CalendarioForm(BaseModelForm):
    class Meta:
        model = Calendario
        fields = ['nombre', 'descripcion', 'fecha_inicio', 'fecha_fin']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_inicio': forms.DateInput(
                                format='%Y-%m-%d',
                                attrs={'class': 'form-control',
                                'type': 'date'}
                            ),
            'fecha_fin': forms.DateInput(
                                format='%Y-%m-%d',
                                attrs={'class': 'form-control',
                                'type': 'date'}
                            ),
        }
