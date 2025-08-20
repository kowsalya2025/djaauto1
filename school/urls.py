from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SchoolViewSet, TeacherViewSet, StudentViewSet, SubjectViewSet

router = DefaultRouter()
router.register("schools", SchoolViewSet)
router.register("students", StudentViewSet)
router.register("teachers", TeacherViewSet)
router.register("subjects", SubjectViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
