from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class ProfileAPITestCase(APITestCase):
    def setUp(self):
        user_data = {
            "username": "john_doe",
            "first_name": "John",
            "last_name": "Doe",
            "file": "profile_picture.jpg",
            "location": "Berlin",
            "tel": "123456789",
            "description": "Business description",
            "working_hours": "9-17",
            "type": "business",
            "email": "john@business.de",
        }

        self.user_data = User.objects.create_user(**user_data)

        self.url = reverse("profile", kwargs={"pk": self.user_data.id})

    def authenticate_user(self):
        authenticated_user_data = {
            "username": "exampleUsername",
            "email": "example@mail.de",
            "password": "examplePassword",
            "type": "customer",
        }

        authenticated_user = User.objects.create_user(**authenticated_user_data)
        self.client.force_authenticate(user=authenticated_user)

    def test_get_user_with_auth(self):
        self.authenticate_user()

        response = self.client.get(self.url)

        expected_response_data = {
            "user": self.user_data.id,
            "username": self.user_data.username,
            "first_name": self.user_data.first_name,
            "last_name": self.user_data.last_name,
            "file": f"http://testserver{self.user_data.file.url}",
            "location": self.user_data.location,
            "tel": self.user_data.tel,
            "description": self.user_data.description,
            "working_hours": self.user_data.working_hours,
            "type": self.user_data.type,
            "email": self.user_data.email,
            "created_at": self.user_data.date_joined.isoformat().replace("+00:00", "Z"),
        }

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_response_data)

    def test_get_user_without_auth(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_nonexistent_user(self):
        url = reverse("profile", kwargs={"pk": 999})

        self.authenticate_user()

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
