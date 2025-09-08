from django import forms
from .models import Equipo
from .models import Lectura

class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = ["numero_serie", "modelo", "direccion", "ciudad"]
        widgets = {
            "numero_serie": forms.TextInput(attrs={"class": "input"}),
            "modelo": forms.TextInput(attrs={"class": "input"}),
            "direccion": forms.TextInput(attrs={"class": "input"}),
            "ciudad": forms.TextInput(attrs={"class": "input"}),
        }

class LecturaForm(forms.ModelForm):
    class Meta:
        model = Lectura
        fields = ["temperatura_entrada", "temperatura_trabajo", "corriente_trabajo"]
        widgets = {
            "temperatura_entrada": forms.NumberInput(attrs={"step": "0.1"}),
            "temperatura_trabajo": forms.NumberInput(attrs={"step": "0.1"}),
            "corriente_trabajo":   forms.NumberInput(attrs={"step": "0.1"}),
        }