from django import forms
from .models import student,course

class StudentForm(forms.ModelForm):
    
    class Meta:
        model = student
        fields = "__all__"
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name',
                'autocomplete': 'name'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age',
                'min': '1',
                'max': '120'
            }),
            'course': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'full_name': 'Full name',
            'age': 'Age',
            'course': 'Course',
        }

class courseForm(forms.ModelForm):
    
    class Meta:
        model = course
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),
        }
        labels = {
            'name': 'Course Name',
        }
