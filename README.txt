LITTLE LEMON RESTAURANT - BACK-END CAPSTONE PROJECT
===================================================

API ENDPOINTS FOR PEER REVIEW
==============================

Please test the following API endpoints:

AUTHENTICATION:
--------------
/auth/users/              - Register new user (POST)
/auth/token/login/        - Login and get token (POST)
/auth/token/logout/       - Logout (POST)

USER REGISTRATION:
-----------------
/api/registration/        - Register new user (POST)

MENU API:
--------
/api/menu/                - List all menu items (GET)
/api/menu/                - Create menu item (POST, auth required)
/api/menu/{id}/           - Get/Update/Delete single item (GET/PUT/DELETE, auth required)

BOOKING API:
-----------
/api/bookings/            - List all bookings (GET, auth required)
/api/bookings/            - Create booking (POST, auth required)
/api/bookings/{id}/       - Get/Update/Delete booking (GET/PUT/DELETE, auth required)


TESTING INSTRUCTIONS
====================

1. REGISTER A USER:
   POST /auth/users/
   Body: {"username": "testuser", "email": "test@test.com", "password": "testpass123"}

2. LOGIN:
   POST /auth/token/login/
   Body: {"username": "testuser", "password": "testpass123"}
   Copy the auth_token from response

3. TEST PROTECTED ENDPOINTS:
   Add header to all requests:
   Authorization: Token your_token_here

4. CREATE A BOOKING:
   POST /api/bookings/
   Header: Authorization: Token your_token_here
   Body: {"name": "John Doe", "no_of_guests": 4, "booking_date": "2024-12-31T19:00:00Z"}

5. LIST BOOKINGS:
   GET /api/bookings/
   Header: Authorization: Token your_token_here


INSTALLATION
============

1. Clone the repository
2. pip install -r requirements.txt
3. python manage.py makemigrations
4. python manage.py migrate
5. python manage.py runserver


STATIC HTML PAGES
=================

/                  - Home page (static HTML)
/api/about/        - About page (static HTML)
/admin/            - Django admin interface


UNIT TESTS
==========

Run tests with:
python manage.py test


DATABASE
========

The project uses SQLite by default.
To use MySQL, update settings.py DATABASES configuration.


PROJECT FEATURES
================

✓ Django serves static HTML content
✓ RESTful API for menu and bookings
✓ Token-based authentication
✓ Database integration (SQLite/MySQL)
✓ Full CRUD operations
✓ Unit tests included
✓ Testable with Insomnia REST client
