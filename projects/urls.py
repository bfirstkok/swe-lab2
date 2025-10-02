from django.urls import path
from . import views

urlpatterns = [
    path("new/", views.project_create, name="project_create"),
]
