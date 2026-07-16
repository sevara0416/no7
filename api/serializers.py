from rest_framework.serializers import ModelSerializer
from .models import Student

class StudentSerializers(ModelSerializer):
    class Meta:
        model=Student
        fields=["id","full_name","email","phone","age","created_at"]
        read_only_fields=["id","created_at"]


