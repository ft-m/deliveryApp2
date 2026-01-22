from rest_framework import permissions


class IsCustomer(permissions.BasePermission):
    """
    Permission check for Customer role.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'CUSTOMER'


class IsRestaurant(permissions.BasePermission):
    """
    Permission check for Restaurant role.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'RESTAURANT'


class IsDeliveryMan(permissions.BasePermission):
    """
    Permission check for DeliveryMan role.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'DELIVERYMAN'


class IsAdmin(permissions.BasePermission):
    """
    Permission check for Admin role.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'ADMIN'


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Object-level permission to only allow owners of an object to edit it.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj.user == request.user
