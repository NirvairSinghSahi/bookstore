from django.db import models
from django.contrib.auth.models import User


class BookManager(models.Manager):
    """Custom manager for Book model"""
    def get_all_books(self):
        """Return all books ordered by title"""
        return self.all().order_by('title')
    
    def get_book_by_id(self, book_id):
        """Return a book by its ID"""
        try:
            return self.get(id=book_id)
        except Book.DoesNotExist:
            return None


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    year = models.IntegerField()
    rating = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = BookManager()
    
    class Meta:
        ordering = ['title']
    
    def __str__(self):
        return f"{self.title} by {self.author}"
