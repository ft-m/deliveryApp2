# Dependency Injection στο Django Backend

Το Django χρησιμοποιεί Dependency Injection μέσω του **built-in dependency injection system** που βασίζεται σε:

## 1. Django's Service Container

Το Django διαθέτει ενσωματωμένο DI container που διαχειρίζεται:
- Models (ORM layer)
- Views/ViewSets
- Serializers
- Permissions

## 2. Παραδείγματα DI στο Project

### Views με Injected Dependencies
```python
class OrderCreateView(generics.CreateAPIView):
    # Injected dependencies
    queryset = Order.objects.all()
    serializer_class = OrderCreateSerializer
    permission_classes = [IsCustomer]  # DI for permissions
```

### Serializers με Model Dependencies
```python
class OrderSerializer(serializers.ModelSerializer):
    # Django ORM models are injected
    class Meta:
        model = Order  # Dependency injection
        fields = [...]
```

### Custom Permissions (RBAC)
```python
class IsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        # Request object injected by Django
        return request.user.role == 'CUSTOMER'
```

## 3. Layered Architecture

```
Controllers (Views)
    ↓
Business Logic (Serializers + Model Methods)
    ↓
Data Layer (Django ORM Models)
    ↓
Database (PostgreSQL)
```

### Παράδειγμα 3-Layer:

**Controller Layer** (`views.py`):
```python
@api_view(['POST'])
@permission_classes([IsRestaurant])
def accept_order(request, pk):
    # Business logic layer called here
    order = get_object_or_404(Order, pk=pk)
    order.status = Order.OrderStatus.ACCEPTED
    order.save()  # Data layer
    return Response(OrderSerializer(order).data)
```

**Business Logic** (`models.py`):
```python
class Order(models.Model):
    def calculate_total(self):
        """Business logic for calculating order total"""
        self.total = self.subtotal + self.delivery_fee + self.tip
        return self.total
```

**Data Layer**: Django ORM (automatic SQL generation)

## 4. Middleware Injection

```python
# settings.py
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # Injected
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Injected
]
```

## 5. Authentication DI

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',  # DI
    ),
}
```

Το Django framework χειρίζεται αυτόματα το dependency injection μέσω:
- Settings configuration
- Class-based views
- Decorators (@api_view, @permission_classes)
- Middleware stack
