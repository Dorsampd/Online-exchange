from django.contrib import admin
from .models import Profile, Project, Proposal, Favorite

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "budget_min", "budget_max", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "description")

@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ("project", "freelancer", "price", "delivery_days", "created_at")

admin.site.register(Favorite)
