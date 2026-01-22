from rest_framework import serializers
from decimal import Decimal
from .models import Order, OrderItem
from restaurants.models import Product
from users.models import RestaurantProfile


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    subtotal = serializers.SerializerMethodField()
    
    class Meta:
        model = OrderItem
        fields = [
            'id', 'product', 'product_name', 'quantity', 
            'price', 'special_instructions', 'subtotal'
        ]
        read_only_fields = ['id', 'price']
    
    def get_subtotal(self, obj):
        return obj.get_subtotal()


class OrderItemCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating order items.
    """
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'special_instructions']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_username = serializers.CharField(source='customer.user.username', read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    delivery_man_username = serializers.CharField(source='delivery_man.user.username', read_only=True, allow_null=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'customer', 'customer_username', 'restaurant', 'restaurant_name',
            'delivery_man', 'delivery_man_username', 'status', 'delivery_address',
            'delivery_instructions', 'subtotal', 'delivery_fee', 'tip', 'total',
            'items', 'created_at', 'updated_at', 'accepted_at', 'delivered_at'
        ]
        read_only_fields = [
            'id', 'customer', 'subtotal', 'total', 
            'created_at', 'updated_at', 'accepted_at', 'delivered_at'
        ]


class OrderCreateSerializer(serializers.Serializer):
    """
    Serializer for creating new orders.
    """
    restaurant = serializers.PrimaryKeyRelatedField(
        queryset=RestaurantProfile.objects.filter(is_active=True)
    )
    delivery_address = serializers.CharField(max_length=255)
    delivery_instructions = serializers.CharField(required=False, allow_blank=True)
    tip = serializers.DecimalField(max_digits=10, decimal_places=2, default=0)
    items = OrderItemCreateSerializer(many=True)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ensure only active restaurants can be chosen for new orders
        self.fields['restaurant'].queryset = RestaurantProfile.objects.filter(is_active=True)
    
    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("Order must contain at least one item")
        return value
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        customer = self.context['request'].user.customer_profile
        
        # Create order
        order = Order.objects.create(
            customer=customer,
            restaurant=validated_data['restaurant'],
            delivery_address=validated_data['delivery_address'],
            delivery_instructions=validated_data.get('delivery_instructions', ''),
            tip=Decimal(str(validated_data.get('tip', 0)))
        )
        
        # Create order items and calculate subtotal
        subtotal = Decimal('0')
        for item_data in items_data:
            product = item_data['product']
            quantity = item_data['quantity']
            price = Decimal(str(product.price))
            
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=price,
                special_instructions=item_data.get('special_instructions', '')
            )
            
            subtotal += price * quantity
        
        # Update order totals
        order.subtotal = subtotal
        order.calculate_total()
        order.save()
        
        return order


class OrderStatusUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating order status.
    """
    class Meta:
        model = Order
        fields = ['status']
