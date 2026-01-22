from rest_framework import serializers
from .models import Category, Product, Review
from users.models import RestaurantProfile


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'restaurant', 'restaurant_name', 'name', 'description',
            'price', 'category', 'category_name', 'image', 'is_available',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for restaurant owners to create/update products.
    """
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'category', 'image', 'is_available']


class RestaurantDetailSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    total_reviews = serializers.SerializerMethodField()
    
    class Meta:
        model = RestaurantProfile
        fields = [
            'id', 'name', 'location', 'description', 'image', 'is_active',
            'products', 'average_rating', 'total_reviews'
        ]
    
    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return 0
    
    def get_total_reviews(self, obj):
        return obj.reviews.count()


class RestaurantListSerializer(serializers.ModelSerializer):
    average_rating = serializers.SerializerMethodField()
    total_reviews = serializers.SerializerMethodField()
    
    class Meta:
        model = RestaurantProfile
        fields = [
            'id', 'name', 'location', 'description', 'image',
            'is_active', 'average_rating', 'total_reviews'
        ]
    
    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return 0
    
    def get_total_reviews(self, obj):
        return obj.reviews.count()


class ReviewSerializer(serializers.ModelSerializer):
    customer_username = serializers.CharField(source='customer.user.username', read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'restaurant', 'restaurant_name', 'customer', 'customer_username',
            'order', 'rating', 'comment', 'restaurant_reply', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'customer', 'created_at', 'updated_at']


class ReviewCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for customers to create reviews.
    """
    class Meta:
        model = Review
        fields = ['restaurant', 'order', 'rating', 'comment']
    
    def validate(self, data):
        # Ensure customer has ordered from this restaurant
        order = data.get('order')
        restaurant = data.get('restaurant')
        
        if order and order.restaurant != restaurant:
            raise serializers.ValidationError("Order does not belong to this restaurant")
        
        return data


class ReviewReplySerializer(serializers.ModelSerializer):
    """
    Serializer for restaurants to reply to reviews.
    """
    class Meta:
        model = Review
        fields = ['restaurant_reply']
