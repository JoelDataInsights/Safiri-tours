from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone
from rest_framework import serializers

from .models import Booking, ContactMessage, Package

User = get_user_model()


class PackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Package
        fields = ['id', 'title','category', 'location', 'description', 'price',
                  'days', 'max_persons', 'image']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message']
        read_only_fields = ['id']


class BookingSerializer(serializers.ModelSerializer):
    package_title = serializers.CharField(source='package.title', read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'package', 'package_title', 'name', 'email', 'travel_date',
                  'destination', 'persons', 'message', 'status', 'amount_due', 'created_at']
        read_only_fields = ['id', 'status', 'amount_due', 'created_at']
        extra_kwargs = {'destination': {'required': False, 'allow_blank': True}}

    def validate_package(self, value):
        if value and not value.is_active:
            raise serializers.ValidationError('This package is not available.')
        return value

    def validate_travel_date(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError('Travel date cannot be in the past.')
        return value

    def validate(self, data):
        package = data.get('package')
        if package and not data.get('destination'):
            data['destination'] = package.location
        if not data.get('destination'):
            raise serializers.ValidationError(
                {'destination': 'Choose a package or enter a destination.'})
        if package and data.get('persons', 1) > package.max_persons:
            raise serializers.ValidationError(
                {'persons': f'This package allows up to {package.max_persons} persons.'})
        return data


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError('That username is taken.')
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']