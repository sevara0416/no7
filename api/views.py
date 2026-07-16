from django.shortcuts import render
from .models import Student
from rest_framework import viewsets
from .serializers import StudentSerializers

class StudentModelViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=StudentSerializers
