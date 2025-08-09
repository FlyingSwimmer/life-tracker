from rest_framework import serializers
from .models import Metric, MetricRecord

class MetricSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metric
        fields = "__all__"
        read_only_fields = ["user"]


class MetricRecordSerializer(serializers.ModelSerializer):
    metric_name = serializers.CharField(source="metric.name", read_only=True)

    class Meta:
        model = MetricRecord
        fields = "__all__"
