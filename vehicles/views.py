from django.shortcuts import render, get_object_or_404
from .models import Vehicle

def home(request):
    featured = Vehicle.objects.all()[:6]
    return render(request, 'vehicles/index.html', {'featured': featured})

def cars(request):
    cars = Vehicle.objects.filter(type='car')
    return render(request, 'vehicles/cars_list.html', {'vehicles': cars, 'title': 'Cars'})

def bikes(request):
    bikes = Vehicle.objects.filter(type='bike')
    return render(request, 'vehicles/bikes_list.html', {'vehicles': bikes, 'title': 'Bikes'})

def vehicle_detail(request, id):
    vehicle = get_object_or_404(Vehicle, id=id)
    return render(request, 'vehicles/vehicle_detail.html', {'vehicle': vehicle})
