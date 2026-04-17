from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('add/', views.create_payment, name='create_payment'),
    path('<int:pk>/edit/', views.edit_payment, name='edit_payment'),
    path('<int:pk>/delete/', views.delete_payment, name='delete_payment'),
]
