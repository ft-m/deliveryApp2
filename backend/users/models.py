from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model with role-based access control.
    Roles: CUSTOMER, RESTAURANT, DELIVERYMAN, ADMIN
    """
    
    class UserRole(models.TextChoices):
        CUSTOMER = 'CUSTOMER', 'Customer'
        RESTAURANT = 'RESTAURANT', 'Restaurant'
        DELIVERYMAN = 'DELIVERYMAN', 'Delivery Man'
        ADMIN = 'ADMIN', 'Admin'
    
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True)
    role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        # Automatically set role to ADMIN for superusers
        if self.is_superuser and self.role == self.UserRole.CUSTOMER:
            self.role = self.UserRole.ADMIN
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.username} ({self.role})"


class CustomerProfile(models.Model):
    """
    Profile for customers with delivery information.
    """
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='customer_profile',
        limit_choices_to={'role': User.UserRole.CUSTOMER}
    )
    address = models.CharField(max_length=255)
    doorbell = models.CharField(max_length=50, blank=True)
    
    def __str__(self):
        return f"Customer: {self.user.username}"


class RestaurantProfile(models.Model):
    """
    Profile for restaurant owners.
    """
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='restaurant_profile',
        limit_choices_to={'role': User.UserRole.RESTAURANT}
    )
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='restaurants/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name


class DeliveryManProfile(models.Model):
    """
    Profile for delivery personnel.
    """
    
    class DeliveryStatus(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        BUSY = 'BUSY', 'Busy'
        OFFLINE = 'OFFLINE', 'Offline'
    
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='deliveryman_profile',
        limit_choices_to={'role': User.UserRole.DELIVERYMAN}
    )
    vehicle_type = models.CharField(max_length=50, blank=True)
    status = models.CharField(
        max_length=20,
        choices=DeliveryStatus.choices,
        default=DeliveryStatus.AVAILABLE
    )
    
    def __str__(self):
        return f"DeliveryMan: {self.user.username}"
