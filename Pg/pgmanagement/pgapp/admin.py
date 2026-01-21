from django.contrib import admin
from .models import Room, Bed, Resident

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_no', 'type', 'food_facility')

@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    list_display = ('bed_no', 'room', 'monthly_rent', 'is_available')

@admin.register(Resident)
class ResidentAdmin(admin.ModelAdmin):
    list_display = ('name', 'assigned_bed', 'joining_date','has_paid')
    list_editable = ('has_paid',) # Isse aap list se hi payment status change kar payenge    


    