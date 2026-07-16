from django.db import models

# Create your models here.

class Student(models.Model):
    full_name=models.CharField(max_length=100, blank=False, null=False)
    age=models.PositiveIntegerField(blank=False, default=0)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=50)
    created_at=models.TimeField(auto_now_add=True)
    # created_date=models.DateField(auto_now_add=True)
    updated_at=models.TimeField(auto_now=True)

    def __str__(self):
        return self.full_name