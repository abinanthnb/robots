from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('devices/', views.device_list, name='device_list'),
    path('devices/add/', views.device_create, name='device_create'),
    path('devices/<int:pk>/edit/', views.device_update, name='device_update'),
    path('devices/<int:pk>/delete/', views.device_delete, name='device_delete'),
    
    path('simulations/', views.simulation_list, name='simulation_list'),
    path('simulations/add/', views.simulation_create, name='simulation_create'),
    path('simulations/<int:pk>/start/', views.start_simulation, name='start_simulation'),
    path('simulations/<int:pk>/stop/', views.stop_simulation, name='stop_simulation'),
    
    path('logs/', views.logs_view, name='logs_view'),
]
