from django.urls import path

from users.api.views import (
    LoginView,
    ProfileRetrieveUpdateView,
    ProfilesListAPIView,
    RegistrationView,
)

urlpatterns = [
    path("registration/", RegistrationView.as_view(), name="registration"),
    path("login/", LoginView.as_view(), name="login"),
    path("profile/<int:pk>/", ProfileRetrieveUpdateView.as_view(), name="profile"),
    path(
        "profiles/business/",
        ProfilesListAPIView.as_view(),
        name="business-profiles",
        kwargs={"queryset_filter": "business"},
    ),
    path(
        "profiles/customer/",
        ProfilesListAPIView.as_view(),
        name="customer-profiles",
        kwargs={"queryset_filter": "customer"},
    ),
]
