from django import forms
from .models import Stationery

class StationeryForm(forms.ModelForm):
    class Meta:
        model = Stationery
        fields = ['name', 'quantity', 'price']
