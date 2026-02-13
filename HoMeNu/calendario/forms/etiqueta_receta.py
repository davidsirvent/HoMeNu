from django import forms
from core.forms import BaseModelForm
from ..models import EtiquetaReceta

class EtiquetaRecetaForm(BaseModelForm):
    class Meta:
        model = EtiquetaReceta
        fields = ['nombre', 'orden']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'orden': forms.NumberInput(attrs={
                'min': '0',
                'step': '1',
                'class': 'form-control-plaintext',
                'readonly': 'readonly'
            })
        }
