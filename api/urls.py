from django.urls import path
from .views import StudentListView, students_create,StudentDetailView,student_update,student_delete

urlpatterns=[
    path("students/", StudentListView),
    path("students/create/", students_create),
    path("students/<int:pk>/", StudentDetailView),
    path("students/update/<int:pk>/", student_update),
    path("students/delete/<int:pk>/", student_delete),
]
