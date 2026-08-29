from rest_framework.routers import DefaultRouter
from django.urls import include, path
from .views import ProjectViewSet, ProposalViewSet, MyProjectsView

router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")

urlpatterns = [
    path("", include(router.urls)),
    path("my/projects/", MyProjectsView.as_view()),
    path("projects/<int:project_id>/proposals/", ProposalViewSet.as_view({"get":"list","post":"create"})),
]
