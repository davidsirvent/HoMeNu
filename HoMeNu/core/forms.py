from django import forms

class BaseModelForm(forms.ModelForm):
    empty_label_default = "Seleccione una opción"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            if hasattr(field, "empty_label"):
                field.empty_label = self.empty_label_default
