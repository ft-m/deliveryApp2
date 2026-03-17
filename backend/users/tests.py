from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import CustomerProfile, User
from users.serializers import CustomerRegistrationSerializer


class UserModelTests(TestCase):
    def test_superuser_defaults_to_admin_role_on_save(self):
        user = User.objects.create_superuser(
            username='admin_user',
            email='admin_user@example.com',
            password='StrongPass123!'
        )

        self.assertEqual(user.role, User.UserRole.ADMIN)


class CustomerRegistrationSerializerTests(TestCase):
    def test_validate_rejects_mismatched_passwords(self):
        serializer = CustomerRegistrationSerializer(data={
            'username': 'customer1',
            'email': 'customer1@example.com',
            'password': 'StrongPass123!',
            'password2': 'DifferentPass123!',
            'phone_number': '1234567890',
            'address': 'Test Street 1',
            'doorbell': 'Bell A',
        })

        self.assertFalse(serializer.is_valid())
        self.assertIn('password', serializer.errors)

    def test_create_persists_customer_and_profile(self):
        serializer = CustomerRegistrationSerializer(data={
            'username': 'customer2',
            'email': 'customer2@example.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'phone_number': '1234567890',
            'address': 'Test Street 2',
            'doorbell': 'Bell B',
        })

        self.assertTrue(serializer.is_valid(), serializer.errors)
        user = serializer.save()

        self.assertEqual(user.role, User.UserRole.CUSTOMER)
        self.assertTrue(CustomerProfile.objects.filter(user=user, address='Test Street 2').exists())


class UserApiTests(APITestCase):
    def setUp(self):
        self.password = 'StrongPass123!'
        self.user = User.objects.create_user(
            username='customer_api',
            email='customer_api@example.com',
            password=self.password,
            role=User.UserRole.CUSTOMER,
        )
        self.profile = CustomerProfile.objects.create(
            user=self.user,
            address='Initial Address',
            doorbell='Old Bell',
        )

    def test_login_returns_tokens_and_user_payload(self):
        response = self.client.post(reverse('token_obtain_pair'), {
            'username': self.user.username,
            'password': self.password,
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertEqual(response.data['user']['role'], User.UserRole.CUSTOMER)

    def test_login_requires_username_and_password(self):
        response = self.client.post(reverse('token_obtain_pair'), {
            'username': self.user.username,
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Username and password are required')

    def test_authenticated_user_can_fetch_profile(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(reverse('user_profile'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], self.user.username)
        self.assertEqual(response.data['customer_profile']['address'], self.profile.address)

    def test_customer_can_update_own_profile(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.patch(reverse('update_customer_profile'), {
            'address': 'Updated Address',
            'doorbell': 'New Bell',
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.address, 'Updated Address')
        self.assertEqual(self.profile.doorbell, 'New Bell')

    def test_non_customer_cannot_update_customer_profile(self):
        restaurant_user = User.objects.create_user(
            username='restaurant_api',
            email='restaurant_api@example.com',
            password='StrongPass123!',
            role=User.UserRole.RESTAURANT,
        )
        self.client.force_authenticate(user=restaurant_user)

        response = self.client.patch(reverse('update_customer_profile'), {
            'address': 'Should Not Work',
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)