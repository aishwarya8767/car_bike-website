from django.urls import path
from . import views

app_name = 'vehicles'

urlpatterns = [
    path('', views.home, name='home'),
    path('cars/', views.cars, name='cars'),
    path('bikes/', views.bikes, name='bikes'),
    path('vehicle/<int:id>/', views.vehicle_detail, name='vehicle_detail'),
]
