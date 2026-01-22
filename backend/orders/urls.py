from django.urls import path
from . import views

urlpatterns = [
    # Customer endpoints
    path('create/', views.create_order, name='create_order'),
    path('my-orders/', views.customer_orders, name='customer_orders'),
    path('<int:pk>/', views.order_detail, name='order_detail'),
    
    # Restaurant endpoints
    path('restaurant/orders/', views.restaurant_orders, name='restaurant_orders'),
    path('restaurant/<int:pk>/accept/', views.accept_order, name='accept_order'),
    path('restaurant/<int:pk>/decline/', views.decline_order, name='decline_order'),
    path('restaurant/<int:pk>/ready/', views.mark_order_ready, name='mark_order_ready'),
    path('restaurant/<int:pk>/status/', views.update_order_status, name='update_order_status'),
    
    # Delivery man endpoints
    path('delivery/available/', views.available_deliveries, name='available_deliveries'),
    path('delivery/my-orders/', views.deliveryman_orders, name='deliveryman_orders'),
    path('delivery/<int:pk>/accept/', views.accept_delivery, name='accept_delivery'),
    path('delivery/<int:pk>/complete/', views.complete_delivery, name='complete_delivery'),
]
