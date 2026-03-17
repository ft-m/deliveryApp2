from decimal import Decimal

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from orders.models import Order
from restaurants.models import Category, Product
from users.models import CustomerProfile, DeliveryManProfile, RestaurantProfile, User


class OrderIntegrationTests(APITestCase):
    def setUp(self):
        self.customer_user = User.objects.create_user(
            username='customer_order',
            email='customer_order@example.com',
            password='StrongPass123!',
            role=User.UserRole.CUSTOMER,
        )
        self.customer_profile = CustomerProfile.objects.create(
            user=self.customer_user,
            address='Customer Street 10',
            doorbell='Bell 10',
        )

        self.restaurant_user = User.objects.create_user(
            username='restaurant_order',
            email='restaurant_order@example.com',
            password='StrongPass123!',
            role=User.UserRole.RESTAURANT,
        )
        self.restaurant_profile = RestaurantProfile.objects.create(
            user=self.restaurant_user,
            name='Test Kitchen',
            location='Athens',
            description='Integration test restaurant',
            is_active=True,
        )

        self.delivery_user = User.objects.create_user(
            username='delivery_order',
            email='delivery_order@example.com',
            password='StrongPass123!',
            role=User.UserRole.DELIVERYMAN,
        )
        self.delivery_profile = DeliveryManProfile.objects.create(
            user=self.delivery_user,
            vehicle_type='Scooter',
        )

        self.category = Category.objects.create(name='Burgers')
        self.product = Product.objects.create(
            restaurant=self.restaurant_profile,
            name='Classic Burger',
            description='Burger for integration testing',
            price=Decimal('8.50'),
            category=self.category,
            is_available=True,
        )

    def test_order_lifecycle_from_creation_to_delivery_completion(self):
        self.client.force_authenticate(user=self.customer_user)
        create_response = self.client.post(reverse('create_order'), {
            'restaurant': self.restaurant_profile.id,
            'delivery_address': 'Customer Street 10',
            'delivery_instructions': 'Call on arrival',
            'tip': '1.50',
            'items': [
                {
                    'product': self.product.id,
                    'quantity': 2,
                    'special_instructions': 'No onions',
                }
            ],
        }, format='json')

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        order_id = create_response.data['id']
        self.assertEqual(create_response.data['status'], Order.OrderStatus.PENDING)
        self.assertEqual(Decimal(create_response.data['subtotal']), Decimal('17.00'))
        self.assertEqual(Decimal(create_response.data['total']), Decimal('19.50'))

        customer_orders_response = self.client.get(reverse('customer_orders'))
        self.assertEqual(customer_orders_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(customer_orders_response.data), 1)

        self.client.force_authenticate(user=self.restaurant_user)
        accept_response = self.client.post(reverse('accept_order', kwargs={'pk': order_id}))
        self.assertEqual(accept_response.status_code, status.HTTP_200_OK)
        self.assertEqual(accept_response.data['status'], Order.OrderStatus.ACCEPTED)

        preparing_response = self.client.patch(reverse('update_order_status', kwargs={'pk': order_id}), {
            'status': Order.OrderStatus.PREPARING,
        }, format='json')
        self.assertEqual(preparing_response.status_code, status.HTTP_200_OK)
        self.assertEqual(preparing_response.data['status'], Order.OrderStatus.PREPARING)

        ready_response = self.client.patch(reverse('update_order_status', kwargs={'pk': order_id}), {
            'status': Order.OrderStatus.READY,
        }, format='json')
        self.assertEqual(ready_response.status_code, status.HTTP_200_OK)
        self.assertEqual(ready_response.data['status'], Order.OrderStatus.READY)

        self.client.force_authenticate(user=self.delivery_user)
        available_response = self.client.get(reverse('available_deliveries'))
        self.assertEqual(available_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(available_response.data), 1)
        self.assertEqual(available_response.data[0]['id'], order_id)

        accept_delivery_response = self.client.post(reverse('accept_delivery', kwargs={'pk': order_id}))
        self.assertEqual(accept_delivery_response.status_code, status.HTTP_200_OK)
        self.assertEqual(accept_delivery_response.data['status'], Order.OrderStatus.PICKED_UP)

        complete_delivery_response = self.client.post(reverse('complete_delivery', kwargs={'pk': order_id}))
        self.assertEqual(complete_delivery_response.status_code, status.HTTP_200_OK)
        self.assertEqual(complete_delivery_response.data['status'], Order.OrderStatus.DELIVERED)

        order = Order.objects.get(pk=order_id)
        self.delivery_profile.refresh_from_db()
        self.assertEqual(order.delivery_man, self.delivery_profile)
        self.assertEqual(order.status, Order.OrderStatus.DELIVERED)
        self.assertIsNotNone(order.accepted_at)
        self.assertIsNotNone(order.delivered_at)
        self.assertEqual(self.delivery_profile.status, DeliveryManProfile.DeliveryStatus.AVAILABLE)

    def test_customer_cannot_create_order_without_items(self):
        self.client.force_authenticate(user=self.customer_user)

        response = self.client.post(reverse('create_order'), {
            'restaurant': self.restaurant_profile.id,
            'delivery_address': 'Customer Street 10',
            'items': [],
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('items', response.data)
