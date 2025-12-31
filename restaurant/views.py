from django.shortcuts import render
from rest_framework import generics, viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer, UserSerializer


# Static HTML view
def index(request):
    """Serve static HTML content"""
    return render(request, 'index.html')


# Menu API Views
class MenuItemsView(generics.ListCreateAPIView):
    """
    GET: List all menu items
    POST: Create a new menu item
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve a single menu item
    PUT: Update a menu item
    DELETE: Delete a menu item
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


# Booking API Views
class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Booking model
    Provides CRUD operations for table bookings
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


# User Registration View
class UserRegistrationView(generics.CreateAPIView):
    """
    POST: Register a new user
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


# Test API endpoint
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def test_api(request):
    """Test endpoint to verify API is working"""
    return Response({
        'message': 'API is working!',
        'user': request.user.username,
        'authenticated': request.user.is_authenticated
    })
