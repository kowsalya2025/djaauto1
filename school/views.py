from rest_framework import viewsets
from .models import School, Teacher, Student, Subject
from .serializers import SchoolSerializer, TeacherSerializer, StudentSerializer, SubjectSerializer


class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all().prefetch_related("students")
    serializer_class = SchoolSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().select_related("school")
    serializer_class = StudentSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all().prefetch_related("subjects")
    serializer_class = TeacherSerializer

