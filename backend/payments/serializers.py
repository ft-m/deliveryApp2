from rest_framework import serializers
from .models import PaymentMethod, Payment


class PaymentMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMethod
        fields = [
            'id', 'payment_type', 'card_last_four', 'card_brand',
            'is_default', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class PaymentMethodCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating payment methods.
    """
    card_number = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = PaymentMethod
        fields = ['payment_type', 'card_number', 'card_brand', 'is_default']
    
    def validate(self, data):
        if data['payment_type'] == PaymentMethod.PaymentType.CARD:
            if 'card_number' not in data:
                raise serializers.ValidationError("Card number is required for card payments")
        return data
    
    def create(self, validated_data):
        card_number = validated_data.pop('card_number', None)
        
        if card_number:
            # In production, integrate with payment gateway
            # For now, just save last 4 digits
            validated_data['card_last_four'] = card_number[-4:]
        
        return super().create(validated_data)


class PaymentSerializer(serializers.ModelSerializer):
    payment_method_details = PaymentMethodSerializer(source='payment_method', read_only=True)
    
    class Meta:
        model = Payment
        fields = [
            'id', 'order', 'payment_method', 'payment_method_details',
            'amount', 'status', 'transaction_id', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PaymentCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating payments.
    """
    class Meta:
        model = Payment
        fields = ['order', 'payment_method']
    
    def create(self, validated_data):
        order = validated_data['order']
        payment_method = validated_data.get('payment_method')
        
        # Create payment with order total
        payment = Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount=order.total,
            status=Payment.PaymentStatus.PENDING
        )
        
        # Simulate payment processing
        # In production, integrate with payment gateway
        if payment_method and payment_method.payment_type == PaymentMethod.PaymentType.CARD:
            # Simulate card payment
            payment.status = Payment.PaymentStatus.COMPLETED
            payment.transaction_id = f"TXN{payment.id:06d}"
        else:
            # Cash on delivery - payment pending
            payment.status = Payment.PaymentStatus.PENDING
        
        payment.save()
        return payment
