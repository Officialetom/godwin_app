from django.contrib import admin
from .models import Category, Candidate, Vote

class CandidateInline(admin.TabularInline):
    model = Candidate
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [CandidateInline]

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ("name", "category")

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ("candidate", "category", "created_at", "user")
    readonly_fields = ("created_at",)
