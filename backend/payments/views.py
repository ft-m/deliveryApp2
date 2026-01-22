from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from users.permissions import IsCustomer
from users.models import CustomerProfile
from .models import PaymentMethod, Payment
from .serializers import (
    PaymentMethodSerializer,
    PaymentMethodCreateSerializer,
    PaymentSerializer,
    PaymentCreateSerializer
)


# Payment Method Views

@api_view(['GET'])
@permission_classes([IsCustomer])
def list_payment_methods(request):
    """
    List all payment methods for the authenticated customer.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    payment_methods = PaymentMethod.objects.filter(customer=customer)
    serializer = PaymentMethodSerializer(payment_methods, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsCustomer])
def create_payment_method(request):
    """
    Add a new payment method for the authenticated customer.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = PaymentMethodCreateSerializer(data=request.data)
    if serializer.is_valid():
        # If this is set as default, unset other defaults
        if serializer.validated_data.get('is_default', False):
            PaymentMethod.objects.filter(customer=customer, is_default=True).update(is_default=False)
        
        payment_method = serializer.save(customer=customer)
        return Response(
            PaymentMethodSerializer(payment_method).data,
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsCustomer])
def delete_payment_method(request, pk):
    """
    Delete a payment method.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    payment_method = get_object_or_404(PaymentMethod, pk=pk, customer=customer)
    payment_method.delete()
    return Response({'message': 'Payment method deleted'}, status=status.HTTP_204_NO_CONTENT)


@api_view(['PATCH'])
@permission_classes([IsCustomer])
def set_default_payment_method(request, pk):
    """
    Set a payment method as default.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    payment_method = get_object_or_404(PaymentMethod, pk=pk, customer=customer)
    
    # Unset other defaults
    PaymentMethod.objects.filter(customer=customer, is_default=True).update(is_default=False)
    
    payment_method.is_default = True
    payment_method.save()
    
    serializer = PaymentMethodSerializer(payment_method)
    return Response(serializer.data)


# Payment Views

@api_view(['POST'])
@permission_classes([IsCustomer])
def create_payment(request):
    """
    Create a payment for an order.
    """
    serializer = PaymentCreateSerializer(data=request.data)
    if serializer.is_valid():
        payment = serializer.save()
        return Response(
            PaymentSerializer(payment).data,
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsCustomer])
def payment_detail(request, pk):
    """
    Get payment details.
    """
    try:
        customer = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    payment = get_object_or_404(Payment, pk=pk, order__customer=customer)
    serializer = PaymentSerializer(payment)
    return Response(serializer.data)
