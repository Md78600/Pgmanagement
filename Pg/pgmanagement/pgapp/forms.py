from django import forms
from .models import Room, Resident

class ResidentForm(forms.ModelForm):
    class Meta:
        model = Resident
        fields = ['name', 'assigned_bed', 'joining_date', 'has_paid']
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }