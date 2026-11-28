from decimal import Decimal
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db import transaction
from django.db.models import F
from accounts.models import CustomerProfile
from stores.models import Store
from cart.models import CartItem
from .models import Order, OrderItem


# Create your views here.


@login_required
@require_POST
def checkout(request):
    customer = get_object_or_404(
        CustomerProfile,
        user=request.user
    )

    with transaction.atomic():
        # قفل کردن اطلاعات مشتری برای جلوگیری از پرداخت هم‌زمان
        customer = CustomerProfile.objects.select_for_update().get(
            pk=customer.pk
        )

        cart_items = list(
            CartItem.objects.filter(
                customer=customer
            ).select_related('product', 'product__store')
        )

        if not cart_items:
            messages.error(request, 'سبد خرید شما خالی است.')
            return redirect('cart_detail')

        # بررسی فعال بودن محصولات
        if any(not item.product.is_active for item in cart_items):
            messages.error(request, 'یکی از محصولات سبد خرید غیرفعال شده است.')
            return redirect('cart_detail')

        total_amount = sum(
            (item.product.price * item.quantity for item in cart_items),
            Decimal('0')
        )

        # بررسی موجودی مشتری
        if customer.balance < total_amount:
            messages.error(request, 'موجودی حساب شما کافی نیست.')
            return redirect('cart_detail')

        # کسر مبلغ از حساب مشتری
        customer.balance -= total_amount
        customer.save(update_fields=['balance'])

        # ایجاد سفارش پرداخت‌شده
        order = Order.objects.create(
            customer=customer,
            total_amount=total_amount,
            status=Order.Status.PAID
        )

        # ایجاد جزئیات سفارش و افزایش موجودی فروشگاه‌ها
        order_items = []

        for item in cart_items:
            order_items.append(
                OrderItem(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )
            )

            Store.objects.filter(
                pk=item.product.store_id
            ).update(
                balance=F('balance') + item.product.price * item.quantity
            )

        OrderItem.objects.bulk_create(order_items)

        # خالی کردن سبد خرید
        CartItem.objects.filter(customer=customer).delete()
    messages.success(request, 'پرداخت با موفقیت انجام شد.')
    return redirect('customer_panel')



@login_required
def order_history(request):
    customer = get_object_or_404(CustomerProfile,user=request.user)
    orders = Order.objects.filter(customer=customer).prefetch_related('items__product')

    return render(request,'order_history.html',{'orders': orders})
