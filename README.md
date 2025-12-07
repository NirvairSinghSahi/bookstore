# Bookstore Application - CPAN 214 Final Project

A Django-based bookstore application with full CRUD functionality, user authentication, and REST API.

## Features

- ✅ Django project with books app
- ✅ Book model with title, author, year, rating, and description
- ✅ Homepage displaying all books
- ✅ Book detail pages
- ✅ Add, edit, and delete books
- ✅ User registration, login, and logout
- ✅ Access restrictions (only logged-in users can add books, only book owners can edit/delete)
- ✅ Django REST Framework API with serializers
- ✅ Beautiful Bootstrap UI with responsive design

## Installation

1. Make sure you have Python 3.x installed
2. Install required packages:
```bash
pip install django djangorestframework
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Open your browser and navigate to `http://127.0.0.1:8000/`

## Project Structure

```
bookstore/
├── bookstore/          # Main project settings
│   ├── settings.py    # Django settings
│   └── urls.py        # Main URL configuration
├── books/             # Books app
│   ├── models.py      # Book model
│   ├── views.py       # View functions
│   ├── forms.py       # Forms for book and user registration
│   ├── admin.py       # Admin configuration
│   ├── urls.py        # App URL configuration
│   └── api/           # REST API
│       ├── views.py   # API views
│       ├── serializers.py  # API serializers
│       └── urls.py     # API URL configuration
└── templates/          # HTML templates
    └── books/          # Book-related templates
```

## API Endpoints

- `GET /api/` - Get all available API routes
- `GET /api/books/` - Get all books
- `GET /api/books/<id>/` - Get a specific book by ID

## Requirements Met

All project requirements from the PDF have been implemented:

1. ✅ Django project called "bookstore"
2. ✅ Books app created and added to INSTALLED_APPS
3. ✅ All routes redirected to books app
4. ✅ Templates created with layout and navbar
5. ✅ Homepage with books and links to individual books
6. ✅ Book detail page by ID
7. ✅ Book model with all required attributes
8. ✅ Book model manager for queries
9. ✅ Book registered in admin
10. ✅ Add book functionality with error handling
11. ✅ Edit book functionality with error handling
12. ✅ Delete book functionality
13. ✅ User registration with validation
14. ✅ User login with validation
15. ✅ User logout
16. ✅ Access restriction for adding books (login required)
17. ✅ Access restriction for editing/deleting (book owner only)
18. ✅ Conditional navbar (register/login/logout/add_book/api)
19. ✅ Django REST Framework installed
20. ✅ API folder with __init__.py
21. ✅ Book serializer created
22. ✅ API routes for getRoutes, getBooks, and getBook by id

## Usage

1. **View Books**: Navigate to the homepage to see all available books
2. **Register**: Click "Register" to create a new account
3. **Login**: Click "Login" to access your account
4. **Add Book**: After logging in, click "Add Book" to add a new book
5. **Edit/Delete**: Only the user who created a book can edit or delete it
6. **API**: Access the REST API at `/api/` endpoints

## Technologies Used

- Django 6.0
- Django REST Framework
- Bootstrap 5.3
- SQLite (default database)

## Author

Created for CPAN 214 - High Level Programming Languages Final Project

