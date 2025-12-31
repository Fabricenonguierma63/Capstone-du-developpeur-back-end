from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from .models import Menu, Booking
from datetime import datetime, timedelta


class MenuTest(TestCase):
    """Test cases for Menu model and API"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        
        # Create test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create auth token
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        # Create test menu items
        self.menu1 = Menu.objects.create(
            title='Pizza',
            price=12.99,
            inventory=10
        )
        self.menu2 = Menu.objects.create(
            title='Burger',
            price=9.99,
            inventory=15
        )
    
    def test_menu_model_str(self):
        """Test Menu model __str__ method"""
        self.assertEqual(str(self.menu1), 'Pizza : 12.99')
    
    def test_get_all_menu_items(self):
        """Test GET all menu items"""
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
    
    def test_get_single_menu_item(self):
        """Test GET single menu item"""
        response = self.client.get(f'/api/menu/{self.menu1.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Pizza')
    
    def test_create_menu_item(self):
        """Test POST create menu item"""
        data = {
            'title': 'Pasta',
            'price': 14.99,
            'inventory': 8
        }
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 3)
    
    def test_update_menu_item(self):
        """Test PUT update menu item"""
        data = {
            'title': 'Pizza Margherita',
            'price': 13.99,
            'inventory': 12
        }
        response = self.client.put(f'/api/menu/{self.menu1.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.menu1.refresh_from_db()
        self.assertEqual(self.menu1.title, 'Pizza Margherita')
    
    def test_delete_menu_item(self):
        """Test DELETE menu item"""
        response = self.client.delete(f'/api/menu/{self.menu1.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Menu.objects.count(), 1)
    
    def test_unauthorized_access(self):
        """Test access without authentication"""
        client_no_auth = APIClient()
        response = client_no_auth.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingTest(TestCase):
    """Test cases for Booking model and API"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        
        # Create test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create auth token
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        # Create test bookings
        self.booking1 = Booking.objects.create(
            name='John Doe',
            no_of_guests=4,
            booking_date=datetime.now() + timedelta(days=1)
        )
        self.booking2 = Booking.objects.create(
            name='Jane Smith',
            no_of_guests=2,
            booking_date=datetime.now() + timedelta(days=2)
        )
    
    def test_booking_model_str(self):
        """Test Booking model __str__ method"""
        self.assertIn('John Doe', str(self.booking1))
    
    def test_get_all_bookings(self):
        """Test GET all bookings"""
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
    
    def test_get_single_booking(self):
        """Test GET single booking"""
        response = self.client.get(f'/api/bookings/{self.booking1.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'John Doe')
    
    def test_create_booking(self):
        """Test POST create booking"""
        future_date = (datetime.now() + timedelta(days=3)).isoformat()
        data = {
            'name': 'Bob Johnson',
            'no_of_guests': 6,
            'booking_date': future_date
        }
        response = self.client.post('/api/bookings/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 3)
    
    def test_update_booking(self):
        """Test PUT update booking"""
        future_date = (datetime.now() + timedelta(days=5)).isoformat()
        data = {
            'name': 'John Doe Updated',
            'no_of_guests': 5,
            'booking_date': future_date
        }
        response = self.client.put(f'/api/bookings/{self.booking1.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking1.refresh_from_db()
        self.assertEqual(self.booking1.name, 'John Doe Updated')
    
    def test_delete_booking(self):
        """Test DELETE booking"""
        response = self.client.delete(f'/api/bookings/{self.booking1.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Booking.objects.count(), 1)


class UserRegistrationTest(TestCase):
    """Test cases for user registration"""
    
    def setUp(self):
        """Set up test client"""
        self.client = APIClient()
    
    def test_user_registration(self):
        """Test POST user registration"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123'
        }
        response = self.client.post('/api/registration/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='newuser').exists())
    
    def test_duplicate_username(self):
        """Test registration with duplicate username"""
        User.objects.create_user(username='existinguser', password='pass123')
        data = {
            'username': 'existinguser',
            'email': 'test@example.com',
            'password': 'newpass123'
        }
        response = self.client.post('/api/registration/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class AuthenticationTest(TestCase):
    """Test cases for authentication"""
    
    def setUp(self):
        """Set up test user"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_token_generation(self):
        """Test token generation on login"""
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post('/api-token-auth/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)
    
    def test_invalid_credentials(self):
        """Test login with invalid credentials"""
        data = {
            'username': 'testuser',
            'password': 'wrongpassword'
        }
        response = self.client.post('/api-token-auth/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
