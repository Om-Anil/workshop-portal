from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from .validators import validate_image_extension, validate_image_size


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    image = models.ImageField(upload_to='profile_pics/', blank=True, default='', validators=[validate_image_extension, validate_image_size])

    def __str__(self):
        return f'{self.user.username} profile'


class Book(models.Model):
    class Availability(models.TextChoices):
        AVAILABLE = 'Available', 'Available'
        RESERVED = 'Reserved', 'Reserved'
        BORROWED = 'Borrowed', 'Borrowed'

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13)
    edition = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    copy_count = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    availability_status = models.CharField(max_length=10, choices=Availability.choices, default=Availability.AVAILABLE)
    description = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', 'title']

    def __str__(self):
        return f'{self.title} by {self.author}'
