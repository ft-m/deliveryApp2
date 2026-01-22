from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Order, OrderItem
from users.models import CustomerProfile, RestaurantProfile, DeliveryManProfile
from users.permissions import IsCustomer, IsRestaurant, IsDeliveryMan
from .serializers import (
    OrderSerializer,
    OrderCreateSerializer,
    OrderStatusUpdateSerializer
)


# Customer Views

@api_view(['POST'])
@permission_classes([IsCustomer])
def create_order(request):
    """
    Create a new order (customers only).
    """
    serializer = OrderCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        order = serializer.save()
        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsCustomer])
def customer_orders(request):
    """
    Get all orders for the authenticated customer.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    orders = Order.objects.filter(customer=customer)
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsCustomer])
def order_detail(request, pk):
    """
    Get order details for customer.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(Order, pk=pk, customer=customer)
    serializer = OrderSerializer(order)
    return Response(serializer.data)


# Restaurant Views

@api_view(['GET'])
@permission_classes([IsRestaurant])
def restaurant_orders(request):
    """
    Get all orders for the authenticated restaurant.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Filter by status if provided
    status_filter = request.query_params.get('status', None)
    orders = Order.objects.filter(restaurant=restaurant)
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsRestaurant])
def accept_order(request, pk):
    """
    Accept an order (restaurant owners only).
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(Order, pk=pk, restaurant=restaurant, status=Order.OrderStatus.PENDING)
    order.status = Order.OrderStatus.ACCEPTED
    order.accepted_at = timezone.now()
    order.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsRestaurant])
def decline_order(request, pk):
    """
    Decline an order (restaurant owners only).
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(Order, pk=pk, restaurant=restaurant, status=Order.OrderStatus.PENDING)
    order.status = Order.OrderStatus.DECLINED
    order.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsRestaurant])
def mark_order_ready(request, pk):
    """
    Mark order as ready for delivery (restaurant owners only).
    Transitions from ACCEPTED to READY status.
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(Order, pk=pk, restaurant=restaurant, status=Order.OrderStatus.ACCEPTED)
    order.status = Order.OrderStatus.READY
    order.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)


@api_view(['PATCH'])
@permission_classes([IsRestaurant])
def update_order_status(request, pk):
    """
    Update order status (restaurant owners only).
    Valid transitions: ACCEPTED -> PREPARING -> READY
    """
    try:
        restaurant = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(Order, pk=pk, restaurant=restaurant)
    
    serializer = OrderStatusUpdateSerializer(order, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(OrderSerializer(order).data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Delivery Man Views

@api_view(['GET'])
@permission_classes([IsDeliveryMan])
def available_deliveries(request):
    """
    Get all orders ready for pickup (delivery men only).
    Shows only READY orders that haven't been assigned to a delivery man yet.
    """
    orders = Order.objects.filter(
        status=Order.OrderStatus.READY,
        delivery_man__isnull=True
    )
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsDeliveryMan])
def deliveryman_orders(request):
    """
    Get all orders assigned to the authenticated delivery man.
    """
    try:
        deliveryman = request.user.deliveryman_profile
    except DeliveryManProfile.DoesNotExist:
        return Response({'error': 'DeliveryMan profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    orders = Order.objects.filter(delivery_man=deliveryman)
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsDeliveryMan])
def accept_delivery(request, pk):
    """
    Accept a delivery order (delivery men only).
    """
    try:
        deliveryman = request.user.deliveryman_profile
    except DeliveryManProfile.DoesNotExist:
        return Response({'error': 'DeliveryMan profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(
        Order, 
        pk=pk, 
        status=Order.OrderStatus.READY,
        delivery_man__isnull=True
    )
    
    order.delivery_man = deliveryman
    order.status = Order.OrderStatus.PICKED_UP
    order.save()
    
    # Update delivery man status
    deliveryman.status = DeliveryManProfile.DeliveryStatus.BUSY
    deliveryman.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsDeliveryMan])
def complete_delivery(request, pk):
    """
    Mark delivery as completed (delivery men only).
    """
    try:
        deliveryman = request.user.deliveryman_profile
    except DeliveryManProfile.DoesNotExist:
        return Response({'error': 'DeliveryMan profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    order = get_object_or_404(
        Order,
        pk=pk,
        delivery_man=deliveryman,
        status=Order.OrderStatus.PICKED_UP
    )
    
    order.status = Order.OrderStatus.DELIVERED
    order.delivered_at = timezone.now()
    order.save()
    
    # Update delivery man status
    deliveryman.status = DeliveryManProfile.DeliveryStatus.AVAILABLE
    deliveryman.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)
