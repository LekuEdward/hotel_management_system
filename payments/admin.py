from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['room', 'guest', 'amount', 'payment_type', 'payment_date']
