from rest_framework.routers import DefaultRouter

from apps.models import Project
from apps.views import ProjectViewSet, TaskViewSet, UserViewSet

urlpatterns = [
]

router = DefaultRouter()

router.register(r'project', ProjectViewSet , basename='project')
urlpatterns += router.urls


router.register(r'task', TaskViewSet , basename='task')
urlpatterns += router.urls

router.register(r'user', UserViewSet , basename='user')
urlpatterns += router.urls
