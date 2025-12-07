from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('', views.get_routes, name='get_routes'),
    path('books/', views.get_books, name='get_books'),
    path('books/<int:book_id>/', views.get_book, name='get_book'),
]

