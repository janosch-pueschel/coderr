from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class RegistrationAPITestCase(APITestCase):
    def test_registration_with_valid_data(self):
        url = reverse("registration")

        registration_data = {
            "username": "exampleUsername",
            "email": "example@mail.de",
            "password": "examplePassword",
            "repeated_password": "examplePassword",
            "type": "customer",
        }

        response = self.client.post(url, registration_data, format="json")

        self.assertEqual(response.data["username"], registration_data["username"])
        self.assertEqual(response.data["email"], registration_data["email"])
        self.assertIn("token", response.data)
        self.assertIn("user_id", response.data)
