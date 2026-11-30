# Generated for Django 5.x.
import django.core.validators
import django.db.models.deletion
import workshops.validators
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", models.ImageField(blank=True, default="", upload_to="profile_pics/", validators=[workshops.validators.validate_image_type, workshops.validators.validate_image_size])),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="profile", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name="Workshop",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=100)),
                ("speaker_name", models.CharField(max_length=100)),
                ("session_date", models.DateField(validators=[workshops.validators.validate_workshop_date])),
                ("venue", models.CharField(max_length=200)),
                ("seat_limit", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1), workshops.validators.validate_positive_seats])),
                ("description", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["session_date", "title"]},
        ),
    ]
