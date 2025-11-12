from django.shortcuts import render, redirect, get_object_or_404
from vehicles.models import Vehicle
from .models import Booking

def book_vehicle(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    if request.method == 'POST':
        name = request.POST.get('name','').strip()
        email = request.POST.get('email','').strip()
        phone = request.POST.get('phone','').strip()
        message = request.POST.get('message','').strip()
        Booking.objects.create(vehicle=vehicle, name=name, email=email, phone=phone, message=message)
        return render(request, 'bookings/booking_success.html', {'vehicle': vehicle})
    return render(request, 'bookings/booking_form.html', {'vehicle': vehicle})
