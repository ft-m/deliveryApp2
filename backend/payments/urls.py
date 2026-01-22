from django.urls import path
from . import views

urlpatterns = [
    # Payment Methods
    path('methods/', views.list_payment_methods, name='list_payment_methods'),
    path('methods/create/', views.create_payment_method, name='create_payment_method'),
    path('methods/<int:pk>/delete/', views.delete_payment_method, name='delete_payment_method'),
    path('methods/<int:pk>/set-default/', views.set_default_payment_method, name='set_default_payment_method'),
    
    # Payments
    path('create/', views.create_payment, name='create_payment'),
    path('<int:pk>/', views.payment_detail, name='payment_detail'),
]
