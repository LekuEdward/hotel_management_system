from django.contrib import admin
from .models import Room, RoomCategory

@admin.register(RoomCategory)
class RoomCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_per_night']

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['room_number', 'category', 'status', 'price_per_night']
    list_filter = ['status', 'category']
