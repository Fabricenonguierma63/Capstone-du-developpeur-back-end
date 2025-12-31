from django.shortcuts import render
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer, UserSerializer


# Static HTML views
def home(request):
    """Render home page with static HTML"""
    return render(request, 'index.html')


def about(request):
    """Render about page with static HTML"""
    return render(request, 'about.html')


# Menu API Views
class MenuItemsView(generics.ListCreateAPIView):
    """
    GET: List all menu items
    POST: Create a new menu item
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve a single menu item
    PUT/PATCH: Update a menu item
    DELETE: Delete a menu item
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


# Booking API Views (ViewSet for full CRUD)
class BookingViewSet(viewsets.ModelViewSet):
    """
    API endpoint for table bookings
    Supports GET, POST, PUT, PATCH, DELETE
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


# User Registration
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user
    POST: Create a new user account
    """
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            'message': 'User created successfully',
            'user': serializer.data
        }, status=201)
    return Response(serializer.errors, status=400)
