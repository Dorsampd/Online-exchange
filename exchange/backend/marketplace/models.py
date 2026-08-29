from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Project(models.Model):
    STATUS = [("open", "باز"), ("working", "در حال انجام"), ("done", "تکمیل شده")]
    title = models.CharField(max_length=180)
    description = models.TextField()
    budget_min = models.PositiveIntegerField()
    budget_max = models.PositiveIntegerField()
    deadline_days = models.PositiveIntegerField(default=30)
    category = models.CharField(max_length=80, default="طراحی سایت")
    tags = models.JSONField(default=list, blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")
    status = models.CharField(max_length=20, choices=STATUS, default="open")
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

class Proposal(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="proposals")
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="proposals")
    price = models.PositiveIntegerField()
    delivery_days = models.PositiveIntegerField()
    cover_letter = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["project", "freelancer"], name="one_proposal_per_user")
        ]

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorites")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="favorites")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "project"], name="one_favorite_per_user")
        ]
