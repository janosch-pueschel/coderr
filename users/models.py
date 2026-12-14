from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class UserType(models.TextChoices):
        CUSTOMER = "customer"
        BUSINESS = "business"

    type = models.CharField(max_length=8, choices=UserType)
