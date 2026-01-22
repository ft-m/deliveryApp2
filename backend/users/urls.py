from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Registration
    path('register/customer/', views.CustomerRegistrationView.as_view(), name='customer_register'),
    path('register/restaurant/', views.RestaurantRegistrationView.as_view(), name='restaurant_register'),
    path('register/deliveryman/', views.DeliveryManRegistrationView.as_view(), name='deliveryman_register'),
    
    # Profile
    path('profile/', views.get_user_profile, name='user_profile'),
    path('profile/customer/', views.update_customer_profile, name='update_customer_profile'),
    path('profile/restaurant/', views.update_restaurant_profile, name='update_restaurant_profile'),
    path('profile/deliveryman/', views.update_deliveryman_profile, name='update_deliveryman_profile'),
    path('profile/delete/', views.delete_account, name='delete_account'),
]
