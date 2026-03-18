from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Sum
from django.utils import timezone
import random

from .models import AntiGravityDevice, Simulation, SimulationLog
from .forms import AntiGravityDeviceForm, SimulationForm

@login_required
def dashboard(request):
    total_devices = AntiGravityDevice.objects.count()
    active_simulations = Simulation.objects.filter(status='Running').count()
    completed_simulations = Simulation.objects.filter(status='Completed').count()
    
    avg_lift_force = Simulation.objects.filter(status='Completed').aggregate(Avg('lift_force'))['lift_force__avg']
    avg_lift_force = round(avg_lift_force, 2) if avg_lift_force else 0.0

    context = {
        'total_devices': total_devices,
        'active_simulations': active_simulations,
        'completed_simulations': completed_simulations,
        'avg_lift_force': avg_lift_force,
    }
    return render(request, 'dashboard.html', context)

@login_required
def device_list(request):
    devices = AntiGravityDevice.objects.all()
    return render(request, 'devices.html', {'devices': devices})

@login_required
def device_create(request):
    if request.method == 'POST':
        form = AntiGravityDeviceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('device_list')
    else:
        form = AntiGravityDeviceForm()
    return render(request, 'device_form.html', {'form': form, 'title': 'Add Device'})

@login_required
def device_update(request, pk):
    device = get_object_or_404(AntiGravityDevice, pk=pk)
    if request.method == 'POST':
        form = AntiGravityDeviceForm(request.POST, instance=device)
        if form.is_valid():
            form.save()
            return redirect('device_list')
    else:
        form = AntiGravityDeviceForm(instance=device)
    return render(request, 'device_form.html', {'form': form, 'title': 'Edit Device'})

@login_required
def device_delete(request, pk):
    device = get_object_or_404(AntiGravityDevice, pk=pk)
    if request.method == 'POST':
        device.delete()
        return redirect('device_list')
    return render(request, 'device_confirm_delete.html', {'device': device})

@login_required
def simulation_list(request):
    simulations = Simulation.objects.all().order_by('-id')
    return render(request, 'simulations.html', {'simulations': simulations})

@login_required
def simulation_create(request):
    if request.method == 'POST':
        form = SimulationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('simulation_list')
    else:
        form = SimulationForm()
    return render(request, 'simulation_form.html', {'form': form, 'title': 'Create Simulation'})

@login_required
def start_simulation(request, pk):
    simulation = get_object_or_404(Simulation, pk=pk)
    device = simulation.device
    
    if simulation.status == 'Pending' and device.status == 'Idle' and device.power_level >= 20:
        # Initial Physics calculation setup
        simulation.status = 'Running'
        simulation.started_at = timezone.now()
        simulation.acceleration = random.uniform(0.5, 2.0) # initial acceleration
        simulation.save()
        
        device.status = 'Active'
        device.field_strength = 1.0 # arbitrary start value
        device.save()
        
        SimulationLog.objects.create(
            simulation=simulation,
            message="Simulation started successfully."
        )
    return redirect('simulation_list')

@login_required
def stop_simulation(request, pk):
    simulation = get_object_or_404(Simulation, pk=pk)
    device = simulation.device
    
    if simulation.status == 'Running':
        # Final Physics calculations (Simulating duration manually here for now)
        # Assuming the duration passed or user manually stopped. 
        # In a real system, a background task like Celery would handle real-time logic.
        simulation.status = 'Completed'
        simulation.completed_at = timezone.now()
        
        # Calculate final values based on simple rules
        # Let's say it ran for `duration` seconds
        duration = simulation.duration
        simulation.velocity = simulation.acceleration * duration
        simulation.lift_force = simulation.mass * (simulation.acceleration + simulation.gravity_value) # basic equation
        simulation.save()
        
        # Device state updates
        power_drain = int(duration * 0.5) # lose 1 power every 2 seconds
        device.power_level = max(0, device.power_level - power_drain)
        device.temperature += float(duration * 0.1) # 0.1 degree per second
        
        if device.power_level < 20:
            device.status = 'Charging'
        else:
            device.status = 'Idle'
            
        device.field_strength = 0.0
        device.save()
        
        SimulationLog.objects.create(
            simulation=simulation,
            message=f"Simulation stopped. Final Lift Force: {simulation.lift_force:.2f}N."
        )
        if device.status == "Charging":
             SimulationLog.objects.create(
                simulation=simulation,
                message=f"Device {device.name} entered Charging state due to low power level."
            )
        
    return redirect('simulation_list')

@login_required
def logs_view(request):
    logs = SimulationLog.objects.all().order_by('-timestamp')
    return render(request, 'logs.html', {'logs': logs})
