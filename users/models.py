from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class UserType(models.TextChoices):
        CUSTOMER = "customer"
        BUSINESS = "business"

    type = models.CharField(max_length=8, choices=UserType)
    file = models.ImageField(blank=True)
    uploaded_at = models.DateTimeField(blank=True, null=True)
    location = models.CharField(blank=True)
    tel = models.CharField(blank=True)
    description = models.TextField(blank=True)
    working_hours = models.CharField(blank=True)
