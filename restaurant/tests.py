import json
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User

from .models import Menu, Booking

class APITestCase(TestCase):
    """Unit tests for API endpoints and authentication."""

    def setUp(self):
        # Create a sample menu item
        self.menu_item = Menu.objects.create(
            name="Test Dish", price=10, menu_item_description="A test menu item"
        )

    def test_menu_api_get(self):
        """The menu API should return JSON with existing menu items."""
        client = Client()
        response = client.get(reverse('menu_api'))
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content.decode())
        # Should contain exactly one menu item
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['fields']['name'], self.menu_item.name)

    def test_booking_api_create_and_duplicate(self):
        """Creating a booking via the API should succeed once and fail on duplicate."""
        client = Client()
        payload = {
            'first_name': 'Bob',
            'reservation_date': '2030-12-25',
            'reservation_slot': 12
        }
        # First post should create the booking
        response = client.post(reverse('bookings_api'), data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        # Ensure booking exists
        self.assertTrue(Booking.objects.filter(first_name='Bob').exists())
        # Second post with same payload should return an error
        response2 = client.post(reverse('bookings_api'), data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response2.status_code, 200)
        self.assertIn('error', response2.content.decode())

    def test_register_view_creates_user(self):
        """Submitting the registration form should create a new user."""
        client = Client()
        response = client.post(reverse('register'), data={
            'username': 'newuser',
            'password1': 'pass1234',
            'password2': 'pass1234'
        })
        # Registration view redirects to home on success
        self.assertEqual(response.status_code, 302)
        # User should exist in the database
        self.assertTrue(User.objects.filter(username='newuser').exists())
