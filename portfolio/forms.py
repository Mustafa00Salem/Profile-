from django import forms
from .models import Contact

class ContactForms(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            'name',
            'email',
            'subject',
            'message',

        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control my-input', 'placeholder': 'Your Name*'}),
            'email': forms.EmailInput(attrs={'class': 'form-control my-input', 'placeholder': 'Your Email*'}),
            'subject': forms.TextInput(attrs={'class': 'form-control my-input', 'placeholder': 'Subject*'}),
            'message': forms.Textarea(attrs={'class': 'form-control my-textarea', 'placeholder': 'Message...', 'rows': 5}),
        }