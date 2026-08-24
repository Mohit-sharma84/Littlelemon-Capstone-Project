from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Menu, Booking


class MenuItemsViewTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.menu_item = Menu.objects.create(title='Greek Salad', price=12.50, inventory=20)

    def test_get_all_menu_items_unauthenticated(self):
        """Anyone should be able to view the menu (read-only)."""
        response = self.client.get(reverse('menu-items'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_menu_item_requires_authentication(self):
        """Unauthenticated users cannot add a menu item."""
        data = {'title': 'Bruschetta', 'price': '8.00', 'inventory': 15}
        response = self.client.post(reverse('menu-items'), data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_item_authenticated(self):
        """Authenticated users can add a menu item."""
        self.client.force_authenticate(user=self.user)
        data = {'title': 'Bruschetta', 'price': '8.00', 'inventory': 15}
        response = self.client.post(reverse('menu-items'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 2)

    def test_get_single_menu_item(self):
        response = self.client.get(reverse('menu-item-detail', args=[self.menu_item.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Greek Salad')


class BookingViewTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='diner', password='testpass123')
        self.booking = Booking.objects.create(
            name='Mario', no_of_guests=4, booking_date='2026-09-01T19:00:00Z'
        )

    def test_booking_list_requires_authentication(self):
        response = self.client.get(reverse('booking-list'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking_authenticated(self):
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'Luigi',
            'no_of_guests': 2,
            'booking_date': '2026-09-02T20:00:00Z',
        }
        response = self.client.post(reverse('booking-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)

    def test_update_booking(self):
        self.client.force_authenticate(user=self.user)
        data = {'name': 'Mario', 'no_of_guests': 6, 'booking_date': '2026-09-01T19:00:00Z'}
        response = self.client.put(
            reverse('booking-detail', args=[self.booking.id]), data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.no_of_guests, 6)

    def test_delete_booking(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(reverse('booking-detail', args=[self.booking.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Booking.objects.count(), 0)
