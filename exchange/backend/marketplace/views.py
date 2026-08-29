from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework import generics, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .models import Profile, Project, Proposal, Favorite
from .serializers import (
    RegisterSerializer, UserSerializer, ProfileSerializer,
    ProjectSerializer, ProposalSerializer
)
from .permissions import IsOwnerOrReadOnly

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class MeView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer
    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        qs = Project.objects.select_related("owner").all()
        q = self.request.query_params.get("q")
        category = self.request.query_params.get("category")
        min_budget = self.request.query_params.get("min_budget")
        max_budget = self.request.query_params.get("max_budget")
        status_q = self.request.query_params.get("status", "open")
        if status_q:
            qs = qs.filter(status=status_q)
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))
        if category:
            qs = qs.filter(category__icontains=category)
        if min_budget:
            qs = qs.filter(budget_max__gte=int(min_budget))
        if max_budget:
            qs = qs.filter(budget_min__lte=int(max_budget))
        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        obj = self.get_object()
        Project.objects.filter(pk=obj.pk).update(views=obj.views + 1)
        obj.views += 1
        return Response(self.get_serializer(obj).data)

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def favorite(self, request, pk=None):
        project = self.get_object()
        favorite, created = Favorite.objects.get_or_create(user=request.user, project=project)
        if not created:
            favorite.delete()
            return Response({"favorited": False})
        return Response({"favorited": True}, status=status.HTTP_201_CREATED)

class ProposalViewSet(viewsets.ModelViewSet):
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Proposal.objects.select_related("freelancer").filter(project_id=self.kwargs.get("project_id"))

    def perform_create(self, serializer):
        project_id = self.kwargs["project_id"]
        serializer.save(project_id=project_id, freelancer=self.request.user)

class MyProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)
