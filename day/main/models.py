from django.db import models
from django.contrib.auth.models import User  # Default Django User model

# Create your models here.

class Metric(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="metrics")
    name: models.CharField = models.CharField(max_length=256)
    
    
    def __str__(self):
        return self.name


class MetricRecord(models.Model):
    metric: models.ForeignKey = models.ForeignKey(to=Metric, null=False, blank=False, on_delete=models.CASCADE)
    record: models.CharField = models.CharField(max_length=64, null=False, blank=False)
    date: models.DateField = models.DateField(auto_now_add=True)
    
    created_at: models.DateTimeField = models.DateTimeField(auto_now_add=True)
    updated_at: models.DateTimeField = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.metric.name} - {self.record} ({self.date})"