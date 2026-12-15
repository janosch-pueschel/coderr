from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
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

        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED, msg=response.data
        )

        user = User.objects.get(username=self.registration_data["username"])
        token = Token.objects.get(user_id=user.id)

        self.assertEqual(response.data["username"], user.username)
        self.assertEqual(response.data["email"], user.email)
        self.assertEqual(response.data["user_id"], user.id)
        self.assertEqual(response.data["token"], token.key)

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
