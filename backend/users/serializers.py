from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, CustomerProfile, RestaurantProfile, DeliveryManProfile


class CustomerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerProfile
        fields = ['address', 'doorbell']


class RestaurantProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantProfile
        fields = ['name', 'location', 'description', 'image', 'is_active']


class DeliveryManProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryManProfile
        fields = ['vehicle_type', 'status']


class UserSerializer(serializers.ModelSerializer):
    customer_profile = CustomerProfileSerializer(required=False)
    restaurant_profile = RestaurantProfileSerializer(required=False)
    deliveryman_profile = DeliveryManProfileSerializer(required=False)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'phone_number', 'role',
            'customer_profile', 'restaurant_profile', 'deliveryman_profile',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class CustomerRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    address = serializers.CharField(required=True)
    doorbell = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'phone_number', 'address', 'doorbell']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        address = validated_data.pop('address')
        doorbell = validated_data.pop('doorbell', '')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone_number=validated_data.get('phone_number', ''),
            role=User.UserRole.CUSTOMER
        )
        
        CustomerProfile.objects.create(
            user=user,
            address=address,
            doorbell=doorbell
        )
        
        return user


class RestaurantRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    name = serializers.CharField(required=True)
    location = serializers.CharField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'phone_number', 'name', 'location']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        name = validated_data.pop('name')
        location = validated_data.pop('location')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone_number=validated_data.get('phone_number', ''),
            role=User.UserRole.RESTAURANT
        )
        
        RestaurantProfile.objects.create(
            user=user,
            name=name,
            location=location
        )
        
        return user


class DeliveryManRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    vehicle_type = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'phone_number', 'vehicle_type']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        vehicle_type = validated_data.pop('vehicle_type', '')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone_number=validated_data.get('phone_number', ''),
            role=User.UserRole.DELIVERYMAN
        )
        
        DeliveryManProfile.objects.create(
            user=user,
            vehicle_type=vehicle_type
        )
        
        return user
