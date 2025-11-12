from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id','name','vehicle','email','phone','date')
    search_fields = ('name','email','vehicle__name')
