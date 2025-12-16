from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema
from rest_framework.viewsets import ModelViewSet
from .models import Project, Task
from apps.serializers import ProjectSerializer, TaskSerializer, UserSerializer


@extend_schema(tags=["projects"])
class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


@extend_schema(tags=["tasks"])
class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

@extend_schema(tags=["users"])
class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer