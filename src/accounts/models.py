from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class user(AbstractUser):
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField(default=18)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name', 'age']


    def __str__(self):
        return self.email