# Little Lemon Restaurant - Back-End Capstone Project

## Project Description

This is a Django-based REST API for the Little Lemon restaurant, featuring table booking management and menu management with user authentication.

## Features

- ✅ Django framework serving static HTML content
- ✅ RESTful API for menu and table bookings
- ✅ User registration and token-based authentication
- ✅ MySQL/SQLite database support
- ✅ Comprehensive unit tests
- ✅ Full CRUD operations
- ✅ Testable with Insomnia REST client

## Installation

### Prerequisites
- Python 3.8+
- pip
- Git

### Setup Instructions

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd capstone_project
```

2. **Install dependencies**
```bash
pip install django djangorestframework djoser
```

3. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Create superuser (optional)**
```bash
python manage.py createsuperuser
```

5. **Run the development server**
```bash
python manage.py runserver
```

6. **Access the application**
- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## API Endpoints (For Peer Review Testing)

### Authentication Endpoints

```
POST /auth/users/
```
Register a new user
- Body: `{"username": "testuser", "email": "test@test.com", "password": "testpass123"}`

```
POST /auth/token/login/
```
Login and obtain authentication token
- Body: `{"username": "testuser", "password": "testpass123"}`
- Response: `{"auth_token": "your_token_here"}`

```
POST /auth/token/logout/
```
Logout (invalidate token)
- Header: `Authorization: Token your_token_here`

### User Registration Endpoint

```
POST /api/registration/
```
Alternative user registration endpoint
- Body: `{"username": "newuser", "email": "new@test.com", "password": "pass123"}`

### Menu API Endpoints

```
GET /api/menu/
```
List all menu items (public access)

```
POST /api/menu/
```
Create a new menu item (authentication required)
- Header: `Authorization: Token your_token_here`
- Body: `{"title": "Pizza", "price": 12.99, "inventory": 10}`

```
GET /api/menu/{id}/
```
Get details of a single menu item
- Header: `Authorization: Token your_token_here`

```
PUT /api/menu/{id}/
```
Update a menu item (authentication required)
- Header: `Authorization: Token your_token_here`
- Body: `{"title": "Updated Pizza", "price": 13.99, "inventory": 15}`

```
DELETE /api/menu/{id}/
```
Delete a menu item (authentication required)
- Header: `Authorization: Token your_token_here`

### Booking API Endpoints

```
GET /api/bookings/
```
List all table bookings (authentication required)
- Header: `Authorization: Token your_token_here`

```
POST /api/bookings/
```
Create a new table booking (authentication required)
- Header: `Authorization: Token your_token_here`
- Body: `{"name": "John Doe", "no_of_guests": 4, "booking_date": "2024-12-31T19:00:00Z"}`

```
GET /api/bookings/{id}/
```
Get details of a single booking
- Header: `Authorization: Token your_token_here`

```
PUT /api/bookings/{id}/
```
Update a booking (authentication required)
- Header: `Authorization: Token your_token_here`
- Body: `{"name": "John Updated", "no_of_guests": 5, "booking_date": "2024-12-31T20:00:00Z"}`

```
DELETE /api/bookings/{id}/
```
Delete a booking (authentication required)
- Header: `Authorization: Token your_token_here`

## Testing with Insomnia

### Step 1: Register a User
- Method: POST
- URL: `http://127.0.0.1:8000/auth/users/`
- Body (JSON):
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "testpass123"
}
```

### Step 2: Login
- Method: POST
- URL: `http://127.0.0.1:8000/auth/token/login/`
- Body (JSON):
```json
{
  "username": "testuser",
  "password": "testpass123"
}
```
- Copy the `auth_token` from the response

### Step 3: Test Protected Endpoints
For all protected endpoints, add this header:
- Header: `Authorization`
- Value: `Token your_token_here`

### Example: Create a Booking
- Method: POST
- URL: `http://127.0.0.1:8000/api/bookings/`
- Header: `Authorization: Token your_token_here`
- Body (JSON):
```json
{
  "name": "Jane Smith",
  "no_of_guests": 6,
  "booking_date": "2024-12-31T19:30:00Z"
}
```

## Running Tests

Run all unit tests:
```bash
python manage.py test
```

Run specific test module:
```bash
python manage.py test LittleLemonAPI.tests
```

## Database Configuration

### Default (SQLite)
The project uses SQLite by default. No additional configuration needed.

### MySQL (Optional)
To use MySQL, update `DATABASES` in `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'littlelemon',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Then install MySQL client:
```bash
pip install mysqlclient
```

## Project Structure

```
capstone_project/
├── LittleLemon/           # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── LittleLemonAPI/        # Main application
│   ├── models.py          # Database models (Menu, Booking)
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # API URL routing
│   ├── admin.py           # Django admin configuration
│   └── tests/             # Unit tests
│       └── __init__.py    # Test cases
├── templates/             # HTML templates
│   ├── index.html         # Home page
│   └── about.html         # About page
├── static/                # Static files (CSS, JS, images)
├── manage.py              # Django management script
└── README.md              # This file
```

## Models

### Menu Model
- `title`: CharField (max 255 characters)
- `price`: DecimalField (10 digits, 2 decimal places)
- `inventory`: IntegerField

### Booking Model
- `name`: CharField (max 255 characters)
- `no_of_guests`: IntegerField
- `booking_date`: DateTimeField

## Technologies Used

- Django 4.2+
- Django REST Framework
- Djoser (Authentication)
- SQLite/MySQL
- Python 3.8+

## Peer Review Checklist

- ✅ Django serves static HTML content
- ✅ Code stored in GitHub repository
- ✅ Backend connects to database (SQLite/MySQL)
- ✅ Menu API implemented
- ✅ Booking API implemented
- ✅ User registration and authentication configured
- ✅ Unit tests included
- ✅ API testable with Insomnia REST client

## Author

Back-End Developer Capstone Project

## License

This project is for educational purposes as part of the Back-End Developer Certificate program.
