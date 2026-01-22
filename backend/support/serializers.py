from rest_framework import serializers
from .models import SupportTicket, TicketMessage


class TicketMessageSerializer(serializers.ModelSerializer):
    sender_username = serializers.CharField(source='sender.username', read_only=True)
    
    class Meta:
        model = TicketMessage
        fields = ['id', 'sender', 'sender_username', 'message', 'is_staff_reply', 'created_at']
        read_only_fields = ['id', 'sender', 'is_staff_reply', 'created_at']


class SupportTicketSerializer(serializers.ModelSerializer):
    customer_username = serializers.CharField(source='customer.username', read_only=True)
    assigned_to_username = serializers.CharField(source='assigned_to.username', read_only=True, allow_null=True)
    messages = TicketMessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = SupportTicket
        fields = [
            'id', 'customer', 'customer_username', 'order', 'assigned_to',
            'assigned_to_username', 'subject', 'description', 'status',
            'priority', 'messages', 'created_at', 'updated_at', 'resolved_at'
        ]
        read_only_fields = ['id', 'customer', 'created_at', 'updated_at', 'resolved_at']


class SupportTicketCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating support tickets.
    """
    class Meta:
        model = SupportTicket
        fields = ['order', 'subject', 'description']


class TicketMessageCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating ticket messages.
    """
    class Meta:
        model = TicketMessage
        fields = ['message']
