from django import forms
from .models import UserRegistrationModel
import re


class UserRegistrationForm(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[A-Za-z ]+',
            'title': 'Enter alphabets only'
        }),
        required=True,
        max_length=100
    )

    loginid = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[A-Za-z0-9]+',
            'title': 'Letters and numbers only'
        }),
        required=True,
        max_length=100
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'pattern': '(?=.*\\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
            'title': 'Must contain at least one number, one uppercase and lowercase letter, and be 8+ characters'
        }),
        required=True,
        max_length=100
    )

    # ✅ Mobile — Only 10 digits allowed
    mobile = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '^[0-9]{10}$',
            'title': 'Enter a valid 10-digit mobile number',
            'maxlength': '10',
            'placeholder': 'Enter 10-digit mobile number'
        }),
        required=True,
        max_length=10
    )

    # ✅ Email — Only Gmail addresses allowed
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'pattern': '^[a-z0-9._%+-]+@gmail\\.com$',
            'title': 'Please enter a valid Gmail address (example@gmail.com)',
            'placeholder': 'Enter Gmail address'
        }),
        required=True,
        max_length=100
    )

    locality = forms.CharField(
        widget=forms.TextInput(),
        required=True,
        max_length=100
    )

    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4,
            'cols': 22
        }),
        required=True,
        max_length=250
    )

    city = forms.CharField(
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'pattern': '[A-Za-z ]+',
            'title': 'Enter characters only'
        }),
        required=True,
        max_length=100
    )

    state = forms.CharField(
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'pattern': '[A-Za-z ]+',
            'title': 'Enter characters only'
        }),
        required=True,
        max_length=100
    )

    status = forms.CharField(
        widget=forms.HiddenInput(),
        initial='waiting',
        max_length=100
    )

    class Meta:
        model = UserRegistrationModel
        fields = '__all__'

    # ✅ Server-side validation (double-check on backend)
    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile')
        if not re.match(r'^[0-9]{10}$', mobile):
            raise forms.ValidationError("Enter a valid 10-digit mobile number")
        return mobile

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError("Please enter a valid Gmail address (must end with @gmail.com).")
        return email
