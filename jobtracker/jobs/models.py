from django.conf import settings
from django.db import models


class Job(models.Model):
    STATUS_CHOICES = [
        ("applied", "Applied"),
        ("interview", "Interview"),
        ("offer", "Offer"),
        ("rejected", "Rejected"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="applied")
    applied_on = models.DateField()
    link = models.URLField(blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-applied_on"]

    def __str__(self):
        return f"{self.company} - {self.role}"
