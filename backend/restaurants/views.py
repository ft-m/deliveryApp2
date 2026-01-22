from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from .models import Category, Product, Review
from users.models import RestaurantProfile
from users.permissions import IsRestaurant, IsCustomer
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    ProductCreateUpdateSerializer,
    RestaurantListSerializer,
    RestaurantDetailSerializer,
    ReviewSerializer,
    ReviewCreateSerializer,
    ReviewReplySerializer
)


# Category Views

class CategoryListView(generics.ListAPIView):
    """
    List all food categories.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


# Restaurant Views

class RestaurantListView(generics.ListAPIView):
    """
    List all active restaurants.
    """
    queryset = RestaurantProfile.objects.filter(is_active=True)
    serializer_class = RestaurantListSerializer
    permission_classes = [AllowAny]


class RestaurantDetailView(generics.RetrieveAPIView):
    """
    Get restaurant details with menu.
    """
    queryset = RestaurantProfile.objects.filter(is_active=True)
    serializer_class = RestaurantDetailSerializer
    permission_classes = [AllowAny]


# Product Views (Restaurant Owner)

@api_view(['GET'])
@permission_classes([IsRestaurant])
def restaurant_products(request):
    """
    Get all products for the authenticated restaurant.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    products = Product.objects.filter(restaurant=restaurant)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsRestaurant])
def create_product(request):
    """
    Create a new product for the authenticated restaurant.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = ProductCreateUpdateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(restaurant=restaurant)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsRestaurant])
def update_product(request, pk):
    """
    Update a product owned by the authenticated restaurant.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    product = get_object_or_404(Product, pk=pk, restaurant=restaurant)
    serializer = ProductCreateUpdateSerializer(product, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsRestaurant])
def delete_product(request, pk):
    """
    Delete a product owned by the authenticated restaurant.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    product = get_object_or_404(Product, pk=pk, restaurant=restaurant)
    product.delete()
    return Response({'message': 'Product deleted successfully'}, status=status.HTTP_204_NO_CONTENT)


# Product Views (Public)

class ProductListView(generics.ListAPIView):
    """
    List all available products, optionally filtered by restaurant.
    """
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_available=True, restaurant__is_active=True)
        restaurant_id = self.request.query_params.get('restaurant', None)
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        return queryset


# Review Views

class ReviewListView(generics.ListAPIView):
    """
    List reviews, optionally filtered by restaurant.
    """
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = Review.objects.all()
        restaurant_id = self.request.query_params.get('restaurant', None)
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        return queryset


@api_view(['POST'])
@permission_classes([IsCustomer])
def create_review(request):
    """
    Create a review for a restaurant (customers only).
    """
    try:
        customer = request.user.customer_profile
    except:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = ReviewCreateSerializer(data=request.data)
    if serializer.is_valid():
        order = serializer.validated_data.get('order')
        restaurant = serializer.validated_data.get('restaurant')

        # If a review already exists for this customer+order, update it instead of raising IntegrityError
        existing = None
        if order:
            existing = Review.objects.filter(customer=customer, order=order).first()

        if existing:
            existing.rating = serializer.validated_data.get('rating', existing.rating)
            existing.comment = serializer.validated_data.get('comment', existing.comment)
            existing.restaurant = restaurant
            existing.save()
            return Response(ReviewSerializer(existing).data, status=status.HTTP_200_OK)

        serializer.save(customer=customer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsRestaurant])
def reply_to_review(request, pk):
    """
    Reply to a review (restaurant owners only).
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    review = get_object_or_404(Review, pk=pk, restaurant=restaurant)
    serializer = ReviewReplySerializer(review, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
