from pathlib import Path

from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
MAX_IMAGE_SIZE = 2 * 1024 * 1024


def validate_image_extension(image):
    extension = Path(image.name).suffix.lower()
    if extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError('Choose a JPG, JPEG, PNG, or WEBP image.')

    expected_formats = {
        '.jpg': 'JPEG', '.jpeg': 'JPEG', '.png': 'PNG', '.webp': 'WEBP',
    }
    try:
        image.seek(0)
        with Image.open(image) as uploaded_image:
            image_format = uploaded_image.format
            uploaded_image.verify()
        if image_format != expected_formats[extension]:
            raise ValidationError('The image content does not match its file extension.')
    except (UnidentifiedImageError, OSError, ValueError):
        raise ValidationError('Upload a valid JPG, JPEG, PNG, or WEBP image.')
    finally:
        image.seek(0)


def validate_image_size(image):
    if image.size > MAX_IMAGE_SIZE:
        raise ValidationError('Profile images must be 2 MB or smaller.')
