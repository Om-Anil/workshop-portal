from pathlib import Path
from django.core.exceptions import ValidationError
from django.utils import timezone

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_SIZE = 2 * 1024 * 1024


def validate_image_type(image):
    ext = Path(image.name).suffix.lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError("Use a JPG, JPEG, PNG, or WEBP image.")


def validate_image_size(image):
    if image.size > MAX_IMAGE_SIZE:
        raise ValidationError("Profile images must be 2 MB or smaller.")


def validate_workshop_date(value):
    if value <= timezone.localdate():
        raise ValidationError("Workshop date must be in the future.")


def validate_positive_seats(value):
    if value <= 0:
        raise ValidationError("Seat limit must be greater than zero.")
