from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('book/<int:vehicle_id>/', views.book_vehicle, name='book_vehicle'),
]
