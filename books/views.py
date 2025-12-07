from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Book
from .forms import BookForm, UserRegistrationForm


def home(request):
    """Homepage displaying all books"""
    books = Book.objects.get_all_books()
    return render(request, 'books/home.html', {'books': books})


def book_detail(request, book_id):
    """Display details of a specific book"""
    book = Book.objects.get_book_by_id(book_id)
    if not book:
        messages.error(request, 'Book not found.')
        return redirect('home')
    return render(request, 'books/book_detail.html', {'book': book})


@login_required
def add_book(request):
    """Add a new book to the database"""
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.created_by = request.user
            book.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_detail', book_id=book.id)
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {'form': form})


@login_required
def edit_book(request, book_id):
    """Edit an existing book"""
    book = get_object_or_404(Book, id=book_id)
    
    # Restrict access to users who posted the book
    if book.created_by != request.user:
        messages.error(request, 'You do not have permission to edit this book.')
        return redirect('book_detail', book_id=book_id)
    
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_detail', book_id=book.id)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/edit_book.html', {'form': form, 'book': book})


@login_required
def delete_book(request, book_id):
    """Delete a book"""
    book = get_object_or_404(Book, id=book_id)
    
    # Restrict access to users who posted the book
    if book.created_by != request.user:
        messages.error(request, 'You do not have permission to delete this book.')
        return redirect('book_detail', book_id=book_id)
    
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('home')
    return render(request, 'books/delete_book.html', {'book': book})


def register(request):
    """User registration with error validation"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'books/register.html', {'form': form})


def login_view(request):
    """User login with error validation"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        # Validate that both fields are provided
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
        else:
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                # Handle 'next' parameter for redirect after login
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                # Use LOGIN_REDIRECT_URL from settings (defaults to 'home')
                from django.conf import settings
                return redirect(settings.LOGIN_REDIRECT_URL)
            else:
                messages.error(request, 'Invalid username or password.')
    
    return render(request, 'books/login.html')


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')
