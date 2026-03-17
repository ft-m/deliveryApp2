from decimal import Decimal

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from orders.models import Order, OrderItem
from restaurants.models import Category, Product
from support.models import SupportTicket
from users.models import CustomerProfile, RestaurantProfile, User


class SupportIntegrationTests(APITestCase):
    def setUp(self):
        self.customer_user = User.objects.create_user(
            username='customer_support',
            email='customer_support@example.com',
            password='StrongPass123!',
            role=User.UserRole.CUSTOMER,
        )
        self.customer_profile = CustomerProfile.objects.create(
            user=self.customer_user,
            address='Support Street 1',
            doorbell='Support Bell',
        )

        self.restaurant_user = User.objects.create_user(
            username='restaurant_support',
            email='restaurant_support@example.com',
            password='StrongPass123!',
            role=User.UserRole.RESTAURANT,
        )
        self.restaurant_profile = RestaurantProfile.objects.create(
            user=self.restaurant_user,
            name='Support Kitchen',
            location='Piraeus',
            is_active=True,
        )

        self.admin_user = User.objects.create_user(
            username='admin_support',
            email='admin_support@example.com',
            password='StrongPass123!',
            role=User.UserRole.ADMIN,
            is_staff=True,
        )

        self.category = Category.objects.create(name='Pizza')
        self.product = Product.objects.create(
            restaurant=self.restaurant_profile,
            name='Margherita',
            price=Decimal('10.00'),
            category=self.category,
        )
        self.order = Order.objects.create(
            customer=self.customer_profile,
            restaurant=self.restaurant_profile,
            delivery_address='Support Street 1',
            subtotal=Decimal('10.00'),
            delivery_fee=Decimal('1.00'),
            tip=Decimal('2.00'),
            total=Decimal('13.00'),
            status=Order.OrderStatus.DELIVERED,
        )
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=1,
            price=Decimal('10.00'),
        )

    def test_customer_and_admin_can_work_ticket_end_to_end(self):
        self.client.force_authenticate(user=self.customer_user)
        create_response = self.client.post(reverse('create_ticket'), {
            'order': self.order.id,
            'subject': 'Order issue',
            'description': 'The order arrived cold.',
        }, format='json')

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        ticket_id = create_response.data['id']
        self.assertEqual(create_response.data['status'], SupportTicket.TicketStatus.OPEN)

        my_tickets_response = self.client.get(reverse('my_tickets'))
        self.assertEqual(my_tickets_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(my_tickets_response.data), 1)
        self.assertEqual(my_tickets_response.data[0]['order'], self.order.id)

        customer_message_response = self.client.post(reverse('add_ticket_message', kwargs={'pk': ticket_id}), {
            'message': 'Please check what happened.',
        }, format='json')
        self.assertEqual(customer_message_response.status_code, status.HTTP_201_CREATED)
        self.assertFalse(customer_message_response.data['is_staff_reply'])

        self.client.force_authenticate(user=self.admin_user)
        all_tickets_response = self.client.get(reverse('all_tickets'))
        self.assertEqual(all_tickets_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(all_tickets_response.data), 1)

        assign_response = self.client.patch(reverse('assign_ticket', kwargs={'pk': ticket_id}), {}, format='json')
        self.assertEqual(assign_response.status_code, status.HTTP_200_OK)
        self.assertEqual(assign_response.data['status'], SupportTicket.TicketStatus.IN_PROGRESS)
        self.assertEqual(assign_response.data['assigned_to'], self.admin_user.id)

        resolve_response = self.client.patch(reverse('update_ticket_status', kwargs={'pk': ticket_id}), {
            'status': SupportTicket.TicketStatus.RESOLVED,
        }, format='json')
        self.assertEqual(resolve_response.status_code, status.HTTP_200_OK)
        self.assertEqual(resolve_response.data['status'], SupportTicket.TicketStatus.RESOLVED)
        self.assertIsNotNone(resolve_response.data['resolved_at'])

        admin_reply_response = self.client.post(reverse('add_ticket_message', kwargs={'pk': ticket_id}), {
            'message': 'We have reviewed your report.',
        }, format='json')
        self.assertEqual(admin_reply_response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(admin_reply_response.data['is_staff_reply'])

        ticket = SupportTicket.objects.get(pk=ticket_id)
        self.assertEqual(ticket.status, SupportTicket.TicketStatus.IN_PROGRESS)
        self.assertEqual(ticket.assigned_to, self.admin_user)
        self.assertEqual(ticket.messages.count(), 2)

    def test_non_admin_cannot_access_admin_ticket_list(self):
        self.client.force_authenticate(user=self.customer_user)

        response = self.client.get(reverse('all_tickets'))

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)