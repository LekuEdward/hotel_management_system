from django.db import models
from rooms.models import Room
from guests.models import Guest

class Payment(models.Model):
    PAYMENT_TYPE_CHOICES = [
        ('mobile_money', 'Mobile Money'),
        ('cash', 'Cash'),
    ]

    guest = models.ForeignKey(Guest, on_delete=models.SET_NULL, null=True, blank=True)
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES)
    payment_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment of UGX {self.amount:,.0f} - {self.room}"
