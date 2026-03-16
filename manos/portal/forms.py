
from django import forms
from .models import Servicio, Afiliado, Categoria, Dependencia

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = [
            "afiliado",
            "categoria",
            "nombre_emprendimiento",
            "descripcion",
            "contacto",
            "ubicacion",
            "redes_sociales",
            "activo",
            "destacado",
        ]
        widgets = {
            'afiliado': forms.Select(attrs={'class': 'tom-select'}),
            'categoria': forms.Select(attrs={'class': 'tom-select'}),
        }

class AfiliadoQuickForm(forms.ModelForm):
    class Meta:
        model = Afiliado
        fields = ['apellido', 'nombre', 'legajo', 'dependencia', 'email']
        widgets = {
            'dependencia': forms.Select(attrs={'class': 'form-select'}),
        }

class CategoriaQuickForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'icono']

class DependenciaQuickForm(forms.ModelForm):
    class Meta:
        model = Dependencia
        fields = ['nombre']
