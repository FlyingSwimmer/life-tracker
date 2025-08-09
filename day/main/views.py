from rest_framework import viewsets, permissions
from .models import Metric, MetricRecord
from .serializers import MetricSerializer, MetricRecordSerializer

class MetricViewSet(viewsets.ModelViewSet):
    serializer_class = MetricSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Metric.objects.all()

    def get_queryset(self):
        return Metric.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MetricRecordViewSet(viewsets.ModelViewSet):
    serializer_class = MetricRecordSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = MetricRecord.objects.all()

    def get_queryset(self):
        return MetricRecord.objects.filter(metric__user=self.request.user)

    def perform_create(self, serializer):
        # Ensure the metric belongs to the current user
        metric = serializer.validated_data["metric"]
        if metric.user != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You don't have permission to add records to this metric.")
        serializer.save()
