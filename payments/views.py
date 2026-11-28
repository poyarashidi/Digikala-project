from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.db.models import F
from accounts.models import CustomerProfile
from .forms import PaymentForm


@login_required
def add_balance(request):
    customer = CustomerProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']
            with transaction.atomic():
                CustomerProfile.objects.filter(pk=customer.pk).update(balance=F('balance') + amount)

            messages.success(request, 'موجودی حساب شما با موفقیت افزایش یافت.')
            return redirect('customer_panel')

    else:
        form = PaymentForm()

    return render(request, 'payment.html', {'form': form})