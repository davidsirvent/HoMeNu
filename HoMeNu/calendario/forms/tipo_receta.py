from django import forms
from ..models import TipoReceta

class TipoRecetaForm(forms.ModelForm):
    class Meta:
        model = TipoReceta
        fields = '__all__'
