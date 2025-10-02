# projects/models.py
from django.db import models

class Project(models.Model):
    name        = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    leader      = models.CharField(max_length=100)
    members     = models.CharField(max_length=500, blank=True)
    start_date  = models.DateField()

    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name