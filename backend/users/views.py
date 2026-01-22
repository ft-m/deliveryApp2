from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import authenticate
from .models import User, CustomerProfile, RestaurantProfile, DeliveryManProfile
from .serializers import (
    UserSerializer,
    CustomerRegistrationSerializer,
    RestaurantRegistrationSerializer,
    DeliveryManRegistrationSerializer,
    CustomerProfileSerializer,
    RestaurantProfileSerializer,
    DeliveryManProfileSerializer
)
from .permissions import IsCustomer, IsRestaurant, IsDeliveryMan


# Login View

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    Custom login endpoint that returns user data with role and JWT tokens.
    """
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response(
            {'error': 'Username and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(request, username=username, password=password)
    
    if user is None:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    refresh = RefreshToken.for_user(user)
    
    return Response({
        'user': UserSerializer(user).data,
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }, status=status.HTTP_200_OK)


# Registration Views

class CustomerRegistrationView(generics.CreateAPIView):
    """
    Register a new customer.
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = CustomerRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class RestaurantRegistrationView(generics.CreateAPIView):
    """
    Register a new restaurant.
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RestaurantRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class DeliveryManRegistrationView(generics.CreateAPIView):
    """
    Register a new delivery man.
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = DeliveryManRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


# Profile Views

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_profile(request):
    """
    Get current user profile with role-specific information.
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsCustomer])
def update_customer_profile(request):
    """
    Update customer profile.
    """
    try:
        profile = request.user.customer_profile
    except CustomerProfile.DoesNotExist:
        return Response({'error': 'Customer profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = CustomerProfileSerializer(profile, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsRestaurant])
def update_restaurant_profile(request):
    """
    Update restaurant profile.
    """
    try:
        profile = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        return Response({'error': 'Restaurant profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = RestaurantProfileSerializer(profile, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsDeliveryMan])
def update_deliveryman_profile(request):
    """
    Update delivery man profile.
    """
    try:
        profile = request.user.deliveryman_profile
    except DeliveryManProfile.DoesNotExist:
        return Response({'error': 'DeliveryMan profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = DeliveryManProfileSerializer(profile, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    """
    Delete the authenticated user's account.
    """
    user = request.user
    user.delete()
    return Response({'message': 'Account deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
