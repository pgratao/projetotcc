from django import forms
from .models import Patrimonio

class PatrimonioForm(forms.ModelForm):
    class Meta:
        model = Patrimonio
        fields = ['descricao', 'numero_patrimonio', 'estado', 'ambiente']
        widgets = {
            'descricao': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_patrimonio': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.TextInput(attrs={'class': 'form-control'}),
            'ambiente': forms.Select(attrs={'class': 'form-control'}),
        }
