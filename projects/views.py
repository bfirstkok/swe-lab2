from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ProjectForm

def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Project created successfully.")
            return redirect("project_create")
    else:
        form = ProjectForm()
    return render(request, "projects/project_form.html", {"form": form})
