from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentModelViewSet

router = DefaultRouter()

router.register("students", StudentModelViewSet)

urlpatterns=[
    path("", include(router.urls)),
]

