from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import SupportTicket, TicketMessage
from users.permissions import IsAdmin
from .serializers import (
    SupportTicketSerializer,
    SupportTicketCreateSerializer,
    TicketMessageSerializer,
    TicketMessageCreateSerializer
)


# Customer Views

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_tickets(request):
    """
    Get all tickets for the authenticated user.
    """
    tickets = SupportTicket.objects.filter(customer=request.user)
    serializer = SupportTicketSerializer(tickets, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_ticket(request):
    """
    Create a new support ticket.
    """
    serializer = SupportTicketCreateSerializer(data=request.data)
    if serializer.is_valid():
        ticket = serializer.save(customer=request.user)
        return Response(
            SupportTicketSerializer(ticket).data,
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ticket_detail(request, pk):
    """
    Get ticket details.
    """
    ticket = get_object_or_404(SupportTicket, pk=pk, customer=request.user)
    serializer = SupportTicketSerializer(ticket)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_ticket_message(request, pk):
    """
    Add a message to a ticket.
    """
    ticket = get_object_or_404(SupportTicket, pk=pk)
    
    # Check if user is customer or admin
    if ticket.customer != request.user and request.user.role != 'ADMIN':
        return Response(
            {'error': 'You do not have permission to access this ticket'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    serializer = TicketMessageCreateSerializer(data=request.data)
    if serializer.is_valid():
        message = serializer.save(
            ticket=ticket,
            sender=request.user,
            is_staff_reply=(request.user.role == 'ADMIN')
        )
        
        # Update ticket status if it's resolved/closed
        if ticket.status in [SupportTicket.TicketStatus.RESOLVED, SupportTicket.TicketStatus.CLOSED]:
            ticket.status = SupportTicket.TicketStatus.IN_PROGRESS
            ticket.save()
        
        return Response(
            TicketMessageSerializer(message).data,
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Admin Views

@api_view(['GET'])
@permission_classes([IsAdmin])
def all_tickets(request):
    """
    Get all support tickets (admin only).
    """
    status_filter = request.query_params.get('status', None)
    tickets = SupportTicket.objects.all()
    
    if status_filter:
        tickets = tickets.filter(status=status_filter)
    
    serializer = SupportTicketSerializer(tickets, many=True)
    return Response(serializer.data)


@api_view(['PATCH'])
@permission_classes([IsAdmin])
def update_ticket_status(request, pk):
    """
    Update ticket status (admin only).
    """
    ticket = get_object_or_404(SupportTicket, pk=pk)
    
    new_status = request.data.get('status')
    if not new_status:
        return Response({'error': 'Status is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    ticket.status = new_status
    
    # Set resolved_at timestamp
    if new_status == SupportTicket.TicketStatus.RESOLVED:
        ticket.resolved_at = timezone.now()
    
    ticket.save()
    
    serializer = SupportTicketSerializer(ticket)
    return Response(serializer.data)


@api_view(['PATCH'])
@permission_classes([IsAdmin])
def assign_ticket(request, pk):
    """
    Assign ticket to an admin (admin only).
    """
    ticket = get_object_or_404(SupportTicket, pk=pk)
    
    # Assign to current admin
    ticket.assigned_to = request.user
    ticket.status = SupportTicket.TicketStatus.IN_PROGRESS
    ticket.save()
    
    serializer = SupportTicketSerializer(ticket)
    return Response(serializer.data)
