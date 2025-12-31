from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from ..models import Menu, Booking
from datetime import datetime, timedelta


class MenuTest(TestCase):
    """Test cases for Menu model and API"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create test menu items
        Menu.objects.create(title="Pizza", price=12.99, inventory=10)
        Menu.objects.create(title="Burger", price=8.99, inventory=15)

    def test_getall_menu(self):
        """Test retrieving all menu items"""
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_menu_authenticated(self):
        """Test creating menu item when authenticated"""
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Pasta',
            'price': 10.99,
            'inventory': 20
        }
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 3)

    def test_create_menu_unauthenticated(self):
        """Test creating menu item when not authenticated (should fail)"""
        data = {
            'title': 'Salad',
            'price': 7.99,
            'inventory': 25
        }
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_single_menu_item(self):
        """Test retrieving a single menu item"""
        menu_item = Menu.objects.first()
        self.client.force_authenticate(user=self.user)
        response = self.client.get(f'/api/menu/{menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], menu_item.title)


class BookingTest(TestCase):
    """Test cases for Booking model and API"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create test bookings
        booking_date = datetime.now() + timedelta(days=1)
        Booking.objects.create(
            name="John Doe",
            no_of_guests=4,
            booking_date=booking_date
        )

    def test_getall_bookings_authenticated(self):
        """Test retrieving all bookings when authenticated"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_getall_bookings_unauthenticated(self):
        """Test retrieving bookings when not authenticated (should fail)"""
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking(self):
        """Test creating a new booking"""
        self.client.force_authenticate(user=self.user)
        booking_date = (datetime.now() + timedelta(days=2)).isoformat()
        data = {
            'name': 'Jane Smith',
            'no_of_guests': 6,
            'booking_date': booking_date
        }
        response = self.client.post('/api/bookings/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)

    def test_update_booking(self):
        """Test updating a booking"""
        self.client.force_authenticate(user=self.user)
        booking = Booking.objects.first()
        data = {
            'name': 'John Updated',
            'no_of_guests': 5,
            'booking_date': booking.booking_date.isoformat()
        }
        response = self.client.put(f'/api/bookings/{booking.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        booking.refresh_from_db()
        self.assertEqual(booking.name, 'John Updated')
        self.assertEqual(booking.no_of_guests, 5)

    def test_delete_booking(self):
        """Test deleting a booking"""
        self.client.force_authenticate(user=self.user)
        booking = Booking.objects.first()
        response = self.client.delete(f'/api/bookings/{booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Booking.objects.count(), 0)


class UserRegistrationTest(TestCase):
    """Test cases for user registration"""
    
    def setUp(self):
        """Set up test client"""
        self.client = APIClient()

    def test_user_registration(self):
        """Test user registration endpoint"""
        data = {
            'username': 'newuser',
            'email': 'newuser@test.com',
            'password': 'newpass123'
        }
        response = self.client.post('/api/registration/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_user_login(self):
        """Test user can obtain authentication token"""
        # Create user first
        User.objects.create_user(
            username='loginuser',
            password='loginpass123'
        )
        
        # Try to login
        data = {
            'username': 'loginuser',
            'password': 'loginpass123'
        }
        response = self.client.post('/auth/token/login/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('auth_token', response.data)


class MenuModelTest(TestCase):
    """Test Menu model"""
    
    def test_create_menu_item(self):
        """Test creating a menu item"""
        menu = Menu.objects.create(
            title="Test Item",
            price=15.99,
            inventory=5
        )
        self.assertEqual(str(menu), "Test Item - $15.99")
        self.assertEqual(menu.title, "Test Item")
        self.assertEqual(menu.price, 15.99)
        self.assertEqual(menu.inventory, 5)


class BookingModelTest(TestCase):
    """Test Booking model"""
    
    def test_create_booking(self):
        """Test creating a booking"""
        booking_date = datetime.now() + timedelta(days=1)
        booking = Booking.objects.create(
            name="Test User",
            no_of_guests=3,
            booking_date=booking_date
        )
        self.assertEqual(booking.name, "Test User")
        self.assertEqual(booking.no_of_guests, 3)
        self.assertIsNotNone(booking.booking_date)
