from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router for ViewSet
router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Static HTML pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    # Menu API endpoints
    path('menu/', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-item-detail'),
    
    # Booking API endpoints (via router)
    path('', include(router.urls)),
    
    # User registration
    path('registration/', views.register_user, name='register'),
]
