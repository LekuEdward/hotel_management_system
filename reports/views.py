from django.shortcuts import render
from rooms.models import Room, RoomCategory
from guests.models import Guest
from payments.models import Payment
from django.db.models import Sum, Count
from django.utils import timezone

def dashboard(request):
    # Room stats
    total_rooms = Room.objects.count()
    available_rooms = Room.objects.filter(status='available').count()
    occupied_rooms = Room.objects.filter(status='not_available').count()

    # Guest stats
    total_guests = Guest.objects.count()
    today = timezone.now().date()
    active_guests = Guest.objects.filter(check_in_date__lte=today, check_out_date__gte=today).count()

    # Payment stats
    total_revenue = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    cash_revenue = Payment.objects.filter(payment_type='cash').aggregate(total=Sum('amount'))['total'] or 0
    mobile_revenue = Payment.objects.filter(payment_type='mobile_money').aggregate(total=Sum('amount'))['total'] or 0
    total_payments = Payment.objects.count()

    # Room category breakdown
    categories = RoomCategory.objects.annotate(
        room_count=Count('room'),
        available_count=Count('room', filter=__import__('django.db.models', fromlist=['Q']).Q(room__status='available')),
    )

    # Recent payments
    recent_payments = Payment.objects.select_related('guest', 'room').order_by('-payment_date')[:5]

    # Recent guests
    recent_guests = Guest.objects.select_related('room').order_by('-created_at')[:5]

    context = {
        'total_rooms': total_rooms,
        'available_rooms': available_rooms,
        'occupied_rooms': occupied_rooms,
        'total_guests': total_guests,
        'active_guests': active_guests,
        'total_revenue': total_revenue,
        'cash_revenue': cash_revenue,
        'mobile_revenue': mobile_revenue,
        'total_payments': total_payments,
        'categories': categories,
        'recent_payments': recent_payments,
        'recent_guests': recent_guests,
        'occupancy_rate': round((occupied_rooms / total_rooms * 100), 1) if total_rooms > 0 else 0,
    }
    return render(request, 'reports/dashboard.html', context)
