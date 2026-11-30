from django.contrib import admin
from .models import Book, Profile


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'availability_status', 'copy_count', 'owner', 'created_at')
    search_fields = ('title', 'author', 'isbn', 'owner__username')
    list_filter = ('availability_status', 'created_at')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'image')
    search_fields = ('user__username', 'user__email')
