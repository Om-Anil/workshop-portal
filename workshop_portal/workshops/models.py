from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from .validators import validate_image_size, validate_image_type, validate_positive_seats, validate_workshop_date


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    image = models.ImageField(upload_to="profile_pics/", default="", blank=True,
                              validators=[validate_image_type, validate_image_size])

    def __str__(self):
        return f"{self.user.username}'s profile"


class Workshop(models.Model):
    title = models.CharField(max_length=100)
    speaker_name = models.CharField(max_length=100)
    session_date = models.DateField(validators=[validate_workshop_date])
    venue = models.CharField(max_length=200)
    seat_limit = models.PositiveIntegerField(validators=[MinValueValidator(1), validate_positive_seats])
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["session_date", "title"]

    def __str__(self):
        return self.title
