from django.contrib.auth.models import User
from rest_framework.serializers import ModelSerializer
from apps.models import Project, Task


class ProjectSerializer(ModelSerializer):
    class Meta:
        model = Project
        fields = "name", "description","create_ad","updated_at"



class TaskSerializer(ModelSerializer):
    class Meta:
        model = Task
        fields = "project_id", "title","description","priority","due_date","create_ad","updated_at","status"


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = "last_name","email","date_joined"

