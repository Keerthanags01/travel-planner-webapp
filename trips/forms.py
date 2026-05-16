from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Trip
from django.forms import DateInput

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip

        fields = [
            'destination',
            'start_date',
            'end_date',
            'budget',
            'notes',
           'expenses', 
            'image'
        ]

        widgets = {
            'start_date': DateInput(attrs={'type': 'date'}),
            'end_date': DateInput(attrs={'type': 'date'}),
        }