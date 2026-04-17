from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Payment
from .forms import PaymentForm

def payment_list(request):
    payments = Payment.objects.select_related('guest', 'room').order_by('-payment_date')
    total_amount = sum(p.amount for p in payments)
    return render(request, 'payments/payment_list.html', {
        'payments': payments,
        'total_amount': total_amount,
    })

def create_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment recorded successfully!')
            return redirect('payments:payment_list')
    else:
        form = PaymentForm()
    return render(request, 'payments/payment_form.html', {'form': form, 'title': 'Record Payment'})

def edit_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment updated!')
            return redirect('payments:payment_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'payments/payment_form.html', {'form': form, 'title': 'Edit Payment'})

def delete_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment deleted.')
        return redirect('payments:payment_list')
    return render(request, 'payments/payment_confirm_delete.html', {'payment': payment})
