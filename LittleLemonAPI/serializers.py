from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Menu, Booking


class MenuSerializer(serializers.ModelSerializer):
    """Serializer for Menu model"""
    class Meta:
        model = Menu
        fields = ['id', 'title', 'price', 'inventory']


class BookingSerializer(serializers.ModelSerializer):
    """Serializer for Booking model"""
    class Meta:
        model = Booking
        fields = ['id', 'name', 'no_of_guests', 'booking_date']


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User registration"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
