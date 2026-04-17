from django import forms
from .models import Rumour

class RumourForm(forms.ModelForm):

    class Meta:
        model = Rumour
        fields = ['title', 'description', 'category', 'image', 'name']

        widgets = {

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter short title (e.g. Exam postponed)'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write full details of the rumour...',
                'rows': 4
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name (optional)'
            }),
        }

        labels = {
            'title': 'Rumour Title',
            'description': 'Description',
            'category': 'Category',
            'image': 'Upload Image (optional)',
            'name': 'Your Name (optional)',
        }