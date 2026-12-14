from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class RegistrationAPITestCase(APITestCase):
    def setUp(self):
        self.url = reverse("registration")
        self.registration_data = {
            "username": "exampleUsername",
            "email": "example@mail.de",
            "password": "examplePassword",
            "repeated_password": "examplePassword",
            "type": "customer",
        }

    def test_registration_with_valid_data(self):

        response = self.client.post(self.url, self.registration_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["username"], self.registration_data["username"])
        self.assertEqual(response.data["email"], self.registration_data["email"])
        self.assertIn("token", response.data)
        self.assertIn("user_id", response.data)

    def test_registration_with_mismatched_passwords(self):
        self.registration_data["repeated_password"] = "wrongPassword"

        response = self.client.post(self.url, self.registration_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_registration_with_taken_username(self):
        additional_registration_data = {
            **self.registration_data,
            "email": "additionalexample@mail.de",
        }
        self.client.post(self.url, self.registration_data, format="json")

        response = self.client.post(
            self.url, additional_registration_data, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_registration_with_taken_email(self):
        additional_registration_data = {
            **self.registration_data,
            "username": "additionalExampleUsername",
        }
        self.client.post(self.url, self.registration_data, format="json")

        response = self.client.post(
            self.url, additional_registration_data, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
