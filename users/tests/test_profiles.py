from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .example_user_data import users_data

from users.models import User


def authenticate_user(client, user=None):
    if user is None:
        user_data = {
            "username": "exampleUsername",
            "email": "example@mail.de",
            "password": "examplePassword",
            "type": "customer",
        }

        user = User.objects.create_user(**user_data)

    client.force_authenticate(user=user)
    return user


def create_test_user():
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

    user = User.objects.create_user(**user_data)

    return user


class ProfileRetrieveAPITestCase(APITestCase):
    def setUp(self):
        self.user_data = create_test_user()

        self.url = reverse("profile", kwargs={"pk": self.user_data.id})

    def test_get_user_with_auth(self):
        authenticate_user(self.client)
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

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_response_data)

    def test_get_user_without_auth(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_nonexistent_user(self):
        url = reverse("profile", kwargs={"pk": 999})
        authenticate_user(self.client)

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class ProfileUpdateAPITestCase(APITestCase):
    def setUp(self):
        self.user_data = create_test_user()

        self.update_user_data = {
            "first_name": "Max",
            "last_name": "Mustermann",
            "location": "Berlin",
            "tel": "987654321",
            "description": "Updated business description",
            "working_hours": "10-18",
            "email": "new_email@business.de",
        }

    def test_patch_user_with_auth_and_permission(self):
        authenticated_user = authenticate_user(self.client)
        url = reverse("profile", kwargs={"pk": authenticated_user.id})

        expected_response_data = {
            "user": authenticated_user.id,
            "username": authenticated_user.username,
            "first_name": self.update_user_data["first_name"],
            "last_name": self.update_user_data["last_name"],
            "file": (
                None if authenticated_user.file == "" else authenticated_user.file.url
            ),
            "location": self.update_user_data["location"],
            "tel": self.update_user_data["tel"],
            "description": self.update_user_data["description"],
            "working_hours": self.update_user_data["working_hours"],
            "type": authenticated_user.type,
            "email": self.update_user_data["email"],
            "created_at": authenticated_user.date_joined.isoformat().replace(
                "+00:00", "Z"
            ),
        }

        response = self.client.patch(url, self.update_user_data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_response_data)

    def test_patch_user_without_auth(self):
        url = reverse("profile", kwargs={"pk": self.user_data.id})
        response = self.client.patch(url, self.update_user_data)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patch_user_without_permission(self):
        url = reverse("profile", kwargs={"pk": self.user_data.id})
        authenticate_user(self.client)

        response = self.client.patch(url, self.update_user_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_patch_nonexistent_user(self):
        url = reverse("profile", kwargs={"pk": 999})
        authenticate_user(self.client)

        response = self.client.patch(url, self.update_user_data)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class ProfileListAPITestCase(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.users = []

        for user_data in users_data:
            user = User.objects.create_user(**user_data)

            cls.users.append(user)

    def setUp(self):
        pass

    def test_get_business_profiles_list_with_auth(self):
        url = reverse("business-profiles")
        authenticate_user(self.client, user=self.users[0])
        expected_response_data_ids = [
            user.id for user in self.users if user.type == "business"
        ]

        response = self.client.get(url)

        response_data_ids = [user["user"] for user in response.data]

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(response_data_ids, expected_response_data_ids)
        for user in response.data:
            self.assertEqual(user["type"], "business")

    def test_get_business_profiles_list_without_auth(self):
        url = reverse("business-profiles")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_customer_profiles_list_with_auth(self):
        url = reverse("customer-profiles")
        authenticate_user(self.client, user=self.users[0])
        expected_response_data_ids = [
            user.id for user in self.users if user.type == "customer"
        ]

        response = self.client.get(url)

        response_data_ids = [user["user"] for user in response.data]

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(response_data_ids, expected_response_data_ids)
        for user in response.data:
            self.assertEqual(user["type"], "customer")

    def test_get_customer_profiles_list_without_auth(self):
        url = reverse("customer-profiles")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
