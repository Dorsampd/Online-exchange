from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile, Project, Proposal, Favorite

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name"]

class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Profile
        fields = ["user", "bio", "skills", "avatar", "created_at"]

class ProjectSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    proposal_count = serializers.IntegerField(source="proposals.count", read_only=True)
    is_favorite = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            "id","title","description","budget_min","budget_max","deadline_days",
            "category","tags","owner","status","views","proposal_count",
            "is_favorite","created_at","updated_at"
        ]

    def get_is_favorite(self, obj):
        user = self.context["request"].user
        return user.is_authenticated and Favorite.objects.filter(user=user, project=obj).exists()

class ProposalSerializer(serializers.ModelSerializer):
    freelancer = UserSerializer(read_only=True)
    class Meta:
        model = Proposal
        fields = ["id","project","freelancer","price","delivery_days","cover_letter","created_at"]
        read_only_fields = ["freelancer"]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ["username", "email", "password", "first_name", "last_name"]

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user)
        return user
