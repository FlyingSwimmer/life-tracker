from django.contrib import admin
from .models import Metric, MetricRecord

@admin.register(Metric)
class MetricAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'user')  # Show ID, name, and associated user
    search_fields = ('name', 'user__username')
    list_filter = ('user',)
    ordering = ('name',)

@admin.register(MetricRecord)
class MetricRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'metric', 'get_user', 'record', 'date', 'created_at', 'updated_at')
    search_fields = ('metric__name', 'record', 'metric__user__username')
    list_filter = ('date',)
    ordering = ('-date',)

    def get_user(self, obj):
        return obj.metric.user.username
    
    get_user.short_description = 'User' 
