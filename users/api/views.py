from rest_framework import permissions
from rest_framework.authtoken.models import Token
from rest_framework.generics import ListAPIView, RetrieveUpdateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView

from users.api.permissions import IsProfileOwnerOrReadOnly
from users.api.serializers import (
    LoginSerializer,
    ProfileSerializer,
    RegistrationSerializer,
)
from users.models import User


class RegistrationView(APIView):
    """Register a user and return an authentication token and user data."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        data = request.data
        serializer = RegistrationSerializer(data=data)

        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        token, _ = Token.objects.get_or_create(user=user)

        return Response(
            {
                "token": token.key,
                "username": user.username,
                "email": user.email,
                "user_id": user.id,
            },
            status=201,
        )


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        data = request.data
        serializer = LoginSerializer(data=data)

        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]

        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "username": user.username,
                "email": user.email,
                "user_id": user.id,
            },
            status=200,
        )


class ProfileRetrieveUpdateView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsProfileOwnerOrReadOnly]

    http_method_names = ["get", "patch"]


class ProfilesListAPIView(ListAPIView):
    serializer_class = ProfileSerializer

    def get_queryset(self):
        user_type = self.kwargs["queryset_filter"]
        return User.objects.filter(type=user_type)
