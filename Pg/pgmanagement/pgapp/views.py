from django.shortcuts import render, redirect, get_object_or_404
from .models import Room, Bed, Resident
from django.db.models import Q
from django.utils import timezone

def dashboard(request):
    # Search aur Filters logic
    query = request.GET.get('search')
    room_filter = request.GET.get('room_type')
    payment_filter = request.GET.get('payment_status')

    residents = Resident.objects.all()
    if query: residents = residents.filter(name__icontains=query)
    if room_filter: residents = residents.filter(assigned_bed__room__type=room_filter)
    if payment_filter == 'paid': residents = residents.filter(has_paid=True)
    elif payment_filter == 'pending': residents = residents.filter(has_paid=False)

    rooms = Room.objects.all()
    
    # Dashboard Counters
    vacant_ac = Bed.objects.filter(is_available=True, room__type='AC').count()
    vacant_non_ac = Bed.objects.filter(is_available=True, room__type='Non-AC').count()
    occupied_total = Bed.objects.filter(is_available=False).count()
    
    context = {
        'rooms': rooms,
        'residents': residents,
        'vacant_ac': vacant_ac,
        'vacant_non_ac': vacant_non_ac,
        'occupied_total': occupied_total,
    }
    return render(request, 'dashboard.html', context)

# --- CUSTOM ADMIN PANEL ---
def manage_pg(request):
    rooms = Room.objects.all()
    beds = Bed.objects.all()
    residents = Resident.objects.all()
    available_beds = Bed.objects.filter(is_available=True)
    
    if request.method == 'POST':
        try:
            # 1. Add Room
            if 'add_room' in request.POST:
                Room.objects.create(
                    room_no=request.POST.get('room_no'),
                    type=request.POST.get('room_type'),
                    food_facility=request.POST.get('food')
                )
                
            # 2. Add Bed
            elif 'add_bed' in request.POST:
                room_id = request.POST.get('room_id')
                if room_id:
                    room_obj = Room.objects.get(id=room_id)
                    Bed.objects.create(
                        room=room_obj,
                        bed_no=request.POST.get('bed_no'),
                        monthly_rent=request.POST.get('rent'),
                        is_available=True
                    )

            # 3. Add Resident (Updated with Phone & Address)
            elif 'add_resident' in request.POST:
                bed_id = request.POST.get('bed_id')
                name = request.POST.get('name')
                phone = request.POST.get('phone')
                address = request.POST.get('address')
                
                if bed_id and name:
                    bed_obj = Bed.objects.get(id=bed_id)
                    Resident.objects.create(
                        name=name,
                        phone_number=phone, # Model field name check karein
                        address=address,      # Model field name check karein
                        assigned_bed=bed_obj,
                        joining_date=timezone.now().date(),
                        has_paid=request.POST.get('has_paid') == 'on'
                    )
                    bed_obj.is_available = False
                    bed_obj.save()

            # 4. Update Resident (Edit logic)
            elif 'update_resident' in request.POST:
                res_id = request.POST.get('res_id')
                resident = get_object_or_404(Resident, id=res_id)
                resident.name = request.POST.get('name')
                resident.phone_number = request.POST.get('phone')
                resident.address = request.POST.get('address')
                resident.save()

            return redirect('manage_pg')
            
        except Exception as e:
            print(f"Error: {e}")
            return render(request, 'manage_pg.html', {'error': f"Error: {e}", 'rooms': rooms, 'residents': residents, 'available_beds': available_beds})

    return render(request, 'manage_pg.html', {
        'rooms': rooms, 'beds': beds, 'residents': residents, 'available_beds': available_beds
    })

# Resident Delete (Checkout)
def delete_resident(request, pk):
    resident = get_object_or_404(Resident, pk=pk)
    # Bed ko wapas available karein
    bed = resident.assigned_bed
    bed.is_available = True
    bed.save()
    resident.delete()
    return redirect('manage_pg')

def delete_room(request, pk):
    get_object_or_404(Room, pk=pk).delete()
    return redirect('manage_pg')

def mark_as_paid(request, pk):
    res = get_object_or_404(Resident, pk=pk)
    res.has_paid = not res.has_paid
    res.save()
    return redirect('manage_pg')