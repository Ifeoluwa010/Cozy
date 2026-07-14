from django import forms

from django import forms

class ConsultationForm(forms.Form):
    # Define the dropdown menu options
    PROJECT_CHOICES = [
        ('living_room', 'Living Room Renovation'),
        ('kitchen', 'Bespoke Kitchen Upgrade'),
        ('complete', 'Complete Structural Interior Design'),
    ]

    # Define the form fields
    full_name = forms.CharField(
        max_length=100, 
        label="Full Name", 
        widget=forms.TextInput(attrs={'placeholder': 'John Doe'})
    )
    
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={'placeholder': 'john@example.com'})
    )
    
    project_type = forms.ChoiceField(
        choices=PROJECT_CHOICES, 
        label="Project Type Focus"
    )
    
    vision = forms.CharField(
        label="Tell Us About Your Project Vision", 
        widget=forms.Textarea(attrs={'rows': 5, 'placeholder': 'Describe what you are looking for...'})
    )