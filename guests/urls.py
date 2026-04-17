from django.urls import path
from . import views

app_name = 'guests'

urlpatterns = [
    path('', views.guest_list, name='guest_list'),
    path('add/', views.create_guest, name='create_guest'),
    path('<int:pk>/', views.guest_detail, name='guest_detail'),
    path('<int:pk>/edit/', views.edit_guest, name='edit_guest'),
    path('<int:pk>/delete/', views.delete_guest, name='delete_guest'),
]
