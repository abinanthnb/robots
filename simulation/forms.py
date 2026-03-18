from django import forms
from .models import AntiGravityDevice, Simulation

class AntiGravityDeviceForm(forms.ModelForm):
    class Meta:
        model = AntiGravityDevice
        fields = ['name', 'device_id', 'status', 'power_level', 'field_strength', 'temperature']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Device Name'}),
            'device_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Unique ID'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'power_level': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'field_strength': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'temperature': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
        }

class SimulationForm(forms.ModelForm):
    class Meta:
        model = Simulation
        fields = ['simulation_id', 'device', 'gravity_value', 'mass', 'duration']
        widgets = {
            'simulation_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Simulation ID'}),
            'device': forms.Select(attrs={'class': 'form-select'}),
            'gravity_value': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'mass': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
