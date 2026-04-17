from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Room, RoomCategory
from .forms import RoomForm, RoomCategoryForm

def room_list(request):
    rooms = Room.objects.select_related('category').all()
    total = rooms.count()
    available = rooms.filter(status='available').count()
    occupied = rooms.filter(status='not_available').count()
    return render(request, 'rooms/room_list.html', {
        'rooms': rooms,
        'total': total,
        'available': available,
        'occupied': occupied,
    })

def create_room(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Room registered successfully!')
            return redirect('rooms:room_list')
    else:
        form = RoomForm()
    return render(request, 'rooms/room_form.html', {'form': form, 'title': 'Register Room'})

def edit_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            form.save()
            messages.success(request, 'Room updated successfully!')
            return redirect('rooms:room_list')
    else:
        form = RoomForm(instance=room)
    return render(request, 'rooms/room_form.html', {'form': form, 'title': 'Edit Room', 'room': room})

def delete_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        room.delete()
        messages.success(request, 'Room deleted.')
        return redirect('rooms:room_list')
    return render(request, 'rooms/room_confirm_delete.html', {'room': room})

def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'rooms/room_detail.html', {'room': room})

def category_list(request):
    categories = RoomCategory.objects.all()
    return render(request, 'rooms/category_list.html', {'categories': categories})

def create_category(request):
    if request.method == 'POST':
        form = RoomCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created!')
            return redirect('rooms:category_list')
    else:
        form = RoomCategoryForm()
    return render(request, 'rooms/category_form.html', {'form': form, 'title': 'Add Room Category'})
