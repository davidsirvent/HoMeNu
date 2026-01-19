from django import forms
from tinymce.widgets import TinyMCE
from ..models import Receta
from core.services.bleach_helper import clean_html

class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = ['nombre', 'descripcion', 'tiempo_preparacion', 'comensales', 'instrucciones']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control'}),
            'tiempo_preparacion': forms.NumberInput(attrs={'min': '1', 'step': '1', 'class': 'form-control'}),
            'comensales': forms.NumberInput(attrs={'min': '1', 'step': '1', 'class': 'form-control'}),
            #'instrucciones': forms.Textarea(attrs={'class': 'form-control'}),
            'instrucciones': TinyMCE(attrs={'class': 'form-control'}),
        }

        # TODO: Cambiar el Textarea de 'instrucciones' por un editor más visual (p. ej.: CKEditorWidget)

    def clean_instrucciones(self):
        instrucciones = self.cleaned_data['instrucciones']
        return clean_html(instrucciones)
