from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, CustomerProfile, RestaurantProfile, DeliveryManProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'role', 'is_staff', 'created_at']
    list_filter = ['role', 'is_staff', 'is_active']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role', 'phone_number')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Role Information', {'fields': ('role', 'email', 'phone_number')}),
    )


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'address', 'doorbell']
    search_fields = ['user__username', 'address']


@admin.register(RestaurantProfile)
class RestaurantProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'location', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'location']


@admin.register(DeliveryManProfile)
class DeliveryManProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'vehicle_type', 'status']
    list_filter = ['status']
    search_fields = ['user__username']
