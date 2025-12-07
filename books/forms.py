from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Book


class BookForm(forms.ModelForm):
    """Form for adding and editing books"""
    class Meta:
        model = Book
        fields = ['title', 'author', 'year', 'rating', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book title'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter publication year'
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter rating (0-10)',
                'step': '0.1',
                'min': '0',
                'max': '10'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book description',
                'rows': 5
            }),
        }
    
    def clean_year(self):
        """Validate year"""
        year = self.cleaned_data.get('year')
        if year and (year < 0 or year > 9999):
            raise forms.ValidationError('Please enter a valid year.')
        return year
    
    def clean_rating(self):
        """Validate rating - accepts integers and decimals"""
        rating = self.cleaned_data.get('rating')
        if rating is not None:
            # Convert to Decimal for proper comparison
            from decimal import Decimal
            try:
                rating_decimal = Decimal(str(rating))
                if rating_decimal < 0 or rating_decimal > 10:
                    raise forms.ValidationError('Rating must be between 0 and 10.')
                # Round to 2 decimal places for consistency
                return round(float(rating_decimal), 2)
            except (ValueError, TypeError):
                raise forms.ValidationError('Please enter a valid number for the rating.')
        return rating


class UserRegistrationForm(UserCreationForm):
    """Form for user registration"""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email'
    }))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    
    def clean_email(self):
        """Validate email uniqueness"""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email
    
    def save(self, commit=True):
        """Save user with email"""
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

