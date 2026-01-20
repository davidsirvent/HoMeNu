from django import forms
from core.forms import BaseModelForm
from ..models import UnidadMedida

class UnidadMedidaForm(BaseModelForm):
    class Meta:
        model = UnidadMedida
        fields = ['nombre', 'abreviatura']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'abreviatura': forms.TextInput(attrs={'class': 'form-control'})
        }
