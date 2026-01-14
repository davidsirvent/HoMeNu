from django import forms
from ..models import Receta

class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = ['nombre', 'descripcion', 'tiempo_preparacion', 'comensales', 'instrucciones']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control'}),
            'tiempo_preparacion': forms.NumberInput(attrs={'min': '1', 'step': '1', 'class': 'form-control'}),
            'comensales': forms.NumberInput(attrs={'min': '1', 'step': '1', 'class': 'form-control'}),
            'instrucciones': forms.Textarea(attrs={'class': 'form-control'}),
        }

        # TODO: Cambiar el Textarea de 'instrucciones' por un editor más visual (p. ej.: CKEditorWidget)
