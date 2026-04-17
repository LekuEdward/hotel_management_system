from django.urls import path
from . import views

app_name = 'rooms'

urlpatterns = [
    path('', views.room_list, name='room_list'),
    path('add/', views.create_room, name='create_room'),
    path('<int:pk>/edit/', views.edit_room, name='edit_room'),
    path('<int:pk>/delete/', views.delete_room, name='delete_room'),
    path('<int:pk>/', views.room_detail, name='room_detail'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.create_category, name='create_category'),
]
