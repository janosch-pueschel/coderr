from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from users.models import User


class LoginAPITestCase(APITestCase):
    def setUp(self):
        self.url = reverse("login")

        registration_data = {
            "username": "exampleUsername",
            "email": "example@mail.de",
            "password": "examplePassword",
            "type": "customer",
        }

        self.user = User.objects.create_user(**registration_data)
        self.login_data = {"username": "exampleUsername", "password": "examplePassword"}

    def test_login_with_valid_data(self):
        response = self.client.post(self.url, self.login_data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        token = Token.objects.get(user_id=self.user.id)

        self.assertEqual(response.data["username"], self.user.username)
        self.assertEqual(response.data["email"], self.user.email)
        self.assertEqual(response.data["user_id"], self.user.id)
        self.assertEqual(response.data["token"], token.key)

    def test_login_with_invalid_username(self):
        self.login_data["username"] = "invalidUsername"

        response = self.client.post(self.url, self.login_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(Token.objects.filter(user=self.user).exists())

    def test_login_with_invalid_password(self):
        self.login_data["password"] = "invalidPassword"

        response = self.client.post(self.url, self.login_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(Token.objects.filter(user=self.user).exists())
