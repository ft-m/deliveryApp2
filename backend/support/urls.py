from django.urls import path
from . import views

urlpatterns = [
    # Customer endpoints
    path('tickets/', views.my_tickets, name='my_tickets'),
    path('tickets/create/', views.create_ticket, name='create_ticket'),
    path('tickets/<int:pk>/', views.ticket_detail, name='ticket_detail'),
    path('tickets/<int:pk>/messages/', views.add_ticket_message, name='add_ticket_message'),
    
    # Admin endpoints
    path('admin/tickets/', views.all_tickets, name='all_tickets'),
    path('admin/tickets/<int:pk>/status/', views.update_ticket_status, name='update_ticket_status'),
    path('admin/tickets/<int:pk>/assign/', views.assign_ticket, name='assign_ticket'),
]
