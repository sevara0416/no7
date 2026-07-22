from django.shortcuts import render
from .models import Student
from rest_framework import viewsets
from .serializers import StudentSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

@api_view(["GET"])
def StudentListView(request):
    students=Student.objects.all()
    serializer = StudentSerializers(students, many=True)
    return Response(serializer.data)

@api_view(["GET","POST"])
def students_create(request):
    if request.method == "GET":
        return Response({"message":"POST request yuborin"})
    serializer = StudentSerializers(data = request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def StudentDetailView(request,pk):
    students=Student.objects.get(pk=pk)
    serializer = StudentSerializers(students)
    return Response(serializer.data)

@api_view(["PUT","PATCH"])
def student_update(request,pk):
    students=Student.objects.get(pk=pk)
    if request.method == "PUT":
        serializer = StudentSerializers(students, data=request.data)
    else:
        serializer=StudentSerializers(students, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
def student_delete(request, pk):
    students=Student.objects.get(pk=pk)
    students.delete()
    return Response({"message":"student ochirildi"}, status=status.HTTP_204_NO_CONTENT)



# class StudentModelViewSet(viewsets.ModelViewSet):
#     queryset=Student.objects.all()
#     serializer_class=StudentSerializers
