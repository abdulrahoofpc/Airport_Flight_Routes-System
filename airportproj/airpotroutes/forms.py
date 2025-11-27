from django import forms
from .models import Airport, Route

class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['code', 'name']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., ABC'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Airport Name'}),
        }

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['airport', 'position', 'duration', 'distance']
        widgets = {
            'airport': forms.Select(attrs={'class': 'form-control'}),
            'position': forms.Select(attrs={'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Duration in minutes'}),
            'distance': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Distance in km'}),
        }

class SearchForm(forms.Form):
    POSITION_CHOICES = [
        ('', 'All'),
        ('left', 'Left'),
        ('right', 'Right'),
    ]
    
    position = forms.ChoiceField(
        choices=POSITION_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    n = forms.IntegerField(
        min_value=1,
        required=True,
        initial=1,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter N value'})
    )