from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

# Create your models here.
class CustomUser(AbstractUser):
    name=models.CharField(max_length=50, blank=False, null=False)
    age=models.PositiveIntegerField(default=18)
    phone_number=models.CharField(max_length=30, blank=False)


class Student(models.Model):
    full_name=models.CharField(max_length=100, blank=False, null=False)
    age=models.PositiveIntegerField(blank=False, default=0)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)
    created_date=models.DateField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name
