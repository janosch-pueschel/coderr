from django.urls import path

from users.api.views import LoginView, ProfileRetrieveUpdateView, RegistrationView

urlpatterns = [
    path("registration/", RegistrationView.as_view(), name="registration"),
    path("login/", LoginView.as_view(), name="login"),
    path("profile/<int:pk>", ProfileRetrieveUpdateView.as_view(), name="profile"),
]
