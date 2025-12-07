from django.urls import path, include
from . import views

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    
    # Book detail
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    
    # Book CRUD operations
    path('add-book/', views.add_book, name='add_book'),
    path('edit-book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('delete-book/<int:book_id>/', views.delete_book, name='delete_book'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # API routes
    path('api/', include('books.api.urls')),
]

