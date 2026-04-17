from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Guest
from .forms import GuestForm

def guest_list(request):
    guests = Guest.objects.select_related('room').all()
    return render(request, 'guests/guest_list.html', {'guests': guests})

def create_guest(request):
    if request.method == 'POST':
        form = GuestForm(request.POST)
        if form.is_valid():
            guest = form.save()
            # Mark room as occupied
            if guest.room:
                guest.room.status = 'not_available'
                guest.room.save()
            messages.success(request, 'Guest registered successfully!')
            return redirect('guests:guest_list')
    else:
        form = GuestForm()
    return render(request, 'guests/guest_form.html', {'form': form, 'title': 'Register Guest'})

def edit_guest(request, pk):
    guest = get_object_or_404(Guest, pk=pk)
    if request.method == 'POST':
        form = GuestForm(request.POST, instance=guest)
        if form.is_valid():
            form.save()
            messages.success(request, 'Guest updated successfully!')
            return redirect('guests:guest_list')
    else:
        form = GuestForm(instance=guest)
    return render(request, 'guests/guest_form.html', {'form': form, 'title': 'Edit Guest', 'guest': guest})

def delete_guest(request, pk):
    guest = get_object_or_404(Guest, pk=pk)
    if request.method == 'POST':
        # Free up the room
        if guest.room:
            guest.room.status = 'available'
            guest.room.save()
        guest.delete()
        messages.success(request, 'Guest deleted.')
        return redirect('guests:guest_list')
    return render(request, 'guests/guest_confirm_delete.html', {'guest': guest})

def guest_detail(request, pk):
    guest = get_object_or_404(Guest, pk=pk)
    return render(request, 'guests/guest_detail.html', {'guest': guest})
