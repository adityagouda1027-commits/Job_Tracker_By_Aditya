from django import forms
from .models import Job


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ["company", "role", "status", "applied_on", "link", "notes"]
        widgets = {"applied_on": forms.DateInput(attrs={"type": "date"})}
