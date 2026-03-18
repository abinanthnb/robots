from django.db import models

# Create your models here.

class AntiGravityDevice(models.Model):
    STATUS_CHOICES = (
        ('Idle', 'Idle'),
        ('Active', 'Active'),
        ('Charging', 'Charging')
    )
    name = models.CharField(max_length=100)
    device_id = models.CharField(max_length=50, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Idle')
    power_level = models.IntegerField(default=100) # 0 to 100
    field_strength = models.FloatField(default=0.0)
    temperature = models.FloatField(default=25.0) # Celsius
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.device_id})"
    
class Simulation(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Running', 'Running'),
        ('Completed', 'Completed')
    )
    simulation_id = models.CharField(max_length=50, unique=True)
    device = models.ForeignKey(AntiGravityDevice, on_delete=models.CASCADE)
    gravity_value = models.FloatField(default=9.81)
    lift_force = models.FloatField(default=0.0)
    mass = models.FloatField(default=0.0)
    acceleration = models.FloatField(default=0.0)
    velocity = models.FloatField(default=0.0)
    duration = models.IntegerField(default=60) # seconds
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.simulation_id
        
class SimulationLog(models.Model):
    simulation = models.ForeignKey(Simulation, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.simulation.simulation_id} - {self.timestamp}"
