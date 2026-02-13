from django import forms
from core.forms import BaseModelForm
from django.forms import inlineformset_factory
from ..models import Calendario, Menu


class MenuForm(BaseModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        campo_etiqueta = self.fields['etiqueta_receta']
        campo_etiqueta.empty_label = 'No aplicar etiqueta'


    class Meta:
        model = Menu
        fields = ['fecha', 'receta', 'tipo_receta', 'etiqueta_receta']
        widgets = {
            'receta': forms.Select(attrs={'class': 'form-control'}),
            'tipo_receta': forms.Select(attrs={'class': 'form-control'}),
            'etiqueta_receta': forms.Select(attrs={'class': 'form-control'}),
            'fecha': forms.DateInput(
                                format='%Y-%m-%d',
                                attrs={'class': 'form-control',
                                'type': 'date'}
                            ),
        }

    def is_valid(self):
        valid = super().is_valid()

        for field_name, field in self.fields.items():
            if field_name in self.errors:
                field.widget.attrs['class'] += ' is-invalid'

        return valid


MenuFormset = inlineformset_factory(
    Calendario,
    Menu,
    fields = ['fecha', 'receta', 'tipo_receta', 'etiqueta_receta'],
    form = MenuForm,
    extra = 1,
    can_delete = False
)
