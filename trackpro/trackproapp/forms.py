from django import forms
from .models import Patrimonio, Ambiente, Movimentacao

# Formulário Patrimônio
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

# Formulário Ambiente
class AmbienteForm(forms.ModelForm):
    class Meta:
        model = Ambiente
        fields = ['nome', 'localizacao']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'localizacao': forms.TextInput(attrs={'class': 'form-control'}),
        }

# Formulário Movimentação
class MovimentacaoForm(forms.ModelForm):
    class Meta:
        model = Movimentacao
        fields = ['patrimonio', 'destino', 'observacao']
        widgets = {
            'patrimonio': forms.Select(attrs={'class': 'form-control'}),
            'destino': forms.Select(attrs={'class': 'form-control'}),
            'observacao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }