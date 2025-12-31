from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router for ViewSets
router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Static HTML
    path('', views.index, name='index'),
    
    # Menu API
    path('menu/', views.MenuItemsView.as_view(), name='menu-list'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-detail'),
    
    # Booking API (using router)
    path('', include(router.urls)),
    
    # User Registration
    path('registration/', views.UserRegistrationView.as_view(), name='user-registration'),
    
    # Test endpoint
    path('test/', views.test_api, name='test-api'),
]
