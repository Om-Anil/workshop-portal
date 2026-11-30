from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Profile, Workshop
from .validators import validate_image_size, validate_image_type


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def clean_username(self):
        username = self.cleaned_data["username"]
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("That username is already taken.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["image"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["image"].widget.attrs["class"] = "form-control"

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image:
            validate_image_type(image)
            validate_image_size(image)
        return image


class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = ["title", "speaker_name", "session_date", "venue", "seat_limit", "description"]
        widgets = {"session_date": forms.DateInput(attrs={"type": "date"}), "description": forms.Textarea(attrs={"rows": 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

    def clean_session_date(self):
        date = self.cleaned_data["session_date"]
        if date <= timezone.localdate():
            raise ValidationError("Choose a future date for the workshop.")
        return date

    def clean_seat_limit(self):
        seats = self.cleaned_data["seat_limit"]
        if seats <= 0:
            raise ValidationError("Seat limit must be greater than zero.")
        return seats
