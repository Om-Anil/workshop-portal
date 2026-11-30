from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from .models import Book, Profile
from .validators import validate_image_extension, validate_image_size


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError('This username is already in use.')
        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError('An account with this email already exists.')
        return email


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['image'].widget.attrs['class'] = 'form-control'

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            validate_image_extension(image)
            validate_image_size(image)
        return image


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'edition', 'copy_count', 'availability_status', 'description']
        widgets = {'description': forms.Textarea(attrs={'rows': 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn'].strip().replace('-', '').replace(' ', '')
        if not isbn.isdigit() or len(isbn) not in (10, 13):
            raise ValidationError('Enter a valid 10 or 13 digit ISBN.')
        return isbn

    def clean_edition(self):
        edition = self.cleaned_data['edition']
        if edition <= 0:
            raise ValidationError('Edition must be greater than zero.')
        return edition

    def clean_copy_count(self):
        copy_count = self.cleaned_data['copy_count']
        if copy_count <= 0:
            raise ValidationError('Copy count must be greater than zero.')
        return copy_count
