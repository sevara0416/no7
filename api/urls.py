from django.urls import path
from .views import StudentListView, students_create,StudentDetailView,student_update,student_delete, RegisterAPIView,ProfileAPIView,LogoutAPIView
from rest_framework_simplejwt.views import(TokenObtainPairView, TokenRefreshView)

urlpatterns=[
    path("students/", StudentListView),
    path("students/create/", students_create),
    path("students/<int:pk>/", StudentDetailView),
    path("students/update/<int:pk>/", student_update),
    path("students/delete/<int:pk>/", student_delete),
    path("register/", RegisterAPIView.as_view()),
    path("profile/", ProfileAPIView.as_view()),
    path("login/", TokenObtainPairView.as_view()),
    path("refresh/", TokenRefreshView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
]
