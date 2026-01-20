from django import forms
from core.forms import BaseModelForm
from django.forms import inlineformset_factory
from ..models import Receta, IngredientesRecetas


class IngredientesRecetasForm(BaseModelForm):

    class Meta:
        model = IngredientesRecetas
        fields = ['ingrediente', 'cantidad', 'unidad_medida']
        widgets = {            
            'ingrediente': forms.Select(attrs={'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={'min': 0.1, 'class': 'form-control'}),
            'unidad_medida': forms.Select(attrs={'class': 'form-control'}),
        }

    def is_valid(self):
        valid = super().is_valid()

        for field_name, field in self.fields.items():
            if field_name in self.errors:
                field.widget.attrs['class'] += ' is-invalid'

        return valid


IngredientesRecetasFormset = inlineformset_factory(
    Receta,
    IngredientesRecetas,
    fields = ('ingrediente', 'cantidad', 'unidad_medida'),
    form = IngredientesRecetasForm,
    extra = 1,
    can_delete = False
)
