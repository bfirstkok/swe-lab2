from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["name", "description", "leader", "members", "start_date"]
        widgets = {
            "name": forms.TextInput(attrs={"class":"form-control","placeholder":"Enter project title"}),
            "description": forms.Textarea(attrs={"class":"form-control","rows":4,"maxlength":"1200","id":"id_description"}),
            "leader": forms.TextInput(attrs={"class":"form-control","placeholder":"ชื่อหัวหน้าโครงงาน"}),
            "members": forms.TextInput(attrs={"class":"form-control","placeholder":"กิตติ, อานนท์, สุพิชชา"}),
            "start_date": forms.DateInput(attrs={"class":"form-control","type":"date"}),
        }
