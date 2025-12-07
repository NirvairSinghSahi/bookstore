from rest_framework import serializers
from books.models import Book


class BookSerializer(serializers.ModelSerializer):
    """Serializer for Book model"""
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'year', 'rating', 'description', 
                  'created_by_username', 'created_at', 'updated_at']
        read_only_fields = ['created_by', 'created_at', 'updated_at']

