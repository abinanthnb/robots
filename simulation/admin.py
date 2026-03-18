from django.contrib import admin
from .models import AntiGravityDevice, Simulation, SimulationLog

@admin.register(AntiGravityDevice)
class AntiGravityDeviceAdmin(admin.ModelAdmin):
    list_display = ('device_id', 'name', 'status', 'power_level', 'temperature')
    list_filter = ('status',)
    search_fields = ('name', 'device_id')

@admin.register(Simulation)
class SimulationAdmin(admin.ModelAdmin):
    list_display = ('simulation_id', 'device', 'status', 'gravity_value', 'started_at', 'completed_at')
    list_filter = ('status',)
    search_fields = ('simulation_id', 'device__name')

@admin.register(SimulationLog)
class SimulationLogAdmin(admin.ModelAdmin):
    list_display = ('simulation', 'timestamp', 'message')
    search_fields = ('simulation__simulation_id', 'message')
