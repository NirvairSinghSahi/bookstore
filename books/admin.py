from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'rating', 'created_by', 'created_at')
    list_filter = ('year', 'rating', 'created_at')
    search_fields = ('title', 'author', 'description')
    readonly_fields = ('created_at', 'updated_at')
