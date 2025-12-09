from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Category(models.Model):
    slug = models.SlugField(max_length=100, unique=True)  # e.g. cat1
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Candidate(models.Model):
    category = models.ForeignKey(Category, related_name='candidates', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} ({self.category.name})"

class Vote(models.Model):
    category = models.ForeignKey(Category, related_name='votes', on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, related_name='votes', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    # optional: record who voted (if using auth)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"Vote for {self.candidate.name} in {self.category.name}"
