from django import forms
from .models import Employe


class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'input full', 'placeholder': 'Nom'}),
            'email': forms.EmailInput(attrs={'class': 'input full', 'placeholder': 'Email'}),
            'poste': forms.TextInput(attrs={'class': 'input full', 'placeholder': 'Poste'}),
            'salaire': forms.NumberInput(attrs={'class': 'input full', 'placeholder': 'Salaire'}),
        }