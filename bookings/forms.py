from datetime import date

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Booking, ContactMessage, Package

User = get_user_model()


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'travel_date', 'package', 'destination', 'persons', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control bg-white border-0', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control bg-white border-0', 'placeholder': 'Your Email'}),
            'travel_date': forms.DateInput(attrs={'class': 'form-control bg-white border-0', 'type': 'date', 'placeholder': 'Travel Date'}),
            'package': forms.Select(attrs={'class': 'form-select bg-white border-0'}),
            'destination': forms.TextInput(attrs={'class': 'form-control bg-white border-0', 'placeholder': 'Destination'}),
            'persons': forms.NumberInput(attrs={'class': 'form-control bg-white border-0', 'min': 1, 'placeholder': 'Persons'}),
            'message': forms.Textarea(attrs={'class': 'form-control bg-white border-0', 'placeholder': 'Special Request', 'style': 'height: 100px'}),
        }

    # These two methods belong to BookingForm, NOT to Meta.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['package'].queryset = Package.objects.filter(is_active=True)
        self.fields['package'].empty_label = 'Custom trip (no package)'
        self.fields['destination'].required = False

    def clean_travel_date(self):
        travel_date = self.cleaned_data['travel_date']
        if travel_date < date.today():
            raise forms.ValidationError('Travel date cannot be in the past.')
        return travel_date

    def clean(self):
        data = super().clean()
        package = data.get('package')
        persons = data.get('persons')

        if package and not data.get('destination'):
            data['destination'] = package.location

        if not data.get('destination'):
            self.add_error('destination', 'Choose a package or enter a destination.')

        if package and persons and persons > package.max_persons:
            self.add_error('persons', f'This package allows a maximum of {package.max_persons} persons.')

        return data


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control border-0', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control border-0', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control border-0', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control border-0', 'placeholder': 'Leave a message here', 'style': 'height: 160px'}),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control') 