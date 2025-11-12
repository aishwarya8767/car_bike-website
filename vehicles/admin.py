from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('id','brand','name','type','price')
    list_filter = ('type','brand')
    search_fields = ('name','brand')
