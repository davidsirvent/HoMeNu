from django import forms
from core.forms import BaseModelForm
from ..models import Ingrediente

class IngredienteForm(BaseModelForm):
    class Meta:
        model = Ingrediente
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'})
        }
