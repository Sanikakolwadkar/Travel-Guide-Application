from django import forms
from .models import Activity,Destination
class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['name', 'description', 'location', 'difficulty', 'image','price', 'destination']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'your-dark-class'})
        }


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['name', 'country', 'description','rating','type','image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'your-dark-class'})
        }

    