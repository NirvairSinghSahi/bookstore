from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from books.models import Book
from .serializers import BookSerializer


@api_view(['GET'])
def get_routes(request):
    """Get all available API routes"""
    routes = {
        'routes': 'api/',
        'get_books': 'api/books/',
        'get_book': 'api/books/<id>/',
    }
    return Response(routes)


@api_view(['GET'])
def get_books(request):
    """Get all books"""
    try:
        books = Book.objects.get_all_books()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def get_book(request, book_id):
    """Get a single book by ID"""
    try:
        book = Book.objects.get_book_by_id(book_id)
        if book:
            serializer = BookSerializer(book)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(
                {'error': 'Book not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

