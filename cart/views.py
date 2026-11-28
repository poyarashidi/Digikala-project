from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from decimal import Decimal
from accounts.models import CustomerProfile
from stores.models import Product
from .models import CartItem


# Create your views here.

@login_required
@require_POST
def add_to_cart(request, product_id):
    customer = get_object_or_404(CustomerProfile, user=request.user)
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart_item, created = CartItem.objects.get_or_create(customer=customer, product=product, defaults={'quantity': 1})

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, 'محصول شما به سبد خرید اضافه شد.')
    return redirect('store_detail', store_id=product.store.id)





@login_required
def cart_detail(request):
    customer = get_object_or_404(CustomerProfile,user=request.user)
    cart_items = CartItem.objects.filter(customer=customer).select_related('product', 'product__store')

    total_price = sum((item.product.price * item.quantity for item in cart_items),Decimal('0'))

    return render(request, 'cart.html', {'cart_items': cart_items,'total_price': total_price})



@login_required
@require_POST
def remove_from_cart(request, item_id):
    customer = get_object_or_404(CustomerProfile,user=request.user)
    cart_item = get_object_or_404(CartItem,id=item_id,customer=customer)

    cart_item.delete()

    messages.success(request, 'محصول از سبد خرید حذف شد.')

    return redirect('cart_detail')


@login_required
@require_POST
def update_cart_item(request, item_id):
    customer = get_object_or_404(CustomerProfile,user=request.user)
    cart_item = get_object_or_404(CartItem,id=item_id,customer=customer)

    try:
        quantity = int(request.POST.get('quantity'))
    except (TypeError, ValueError):
        messages.error(request, 'تعداد واردشده معتبر نیست.')
        return redirect('cart_detail')

    if quantity < 1:
        messages.error(request, 'تعداد باید حداقل ۱ باشد.')
        return redirect('cart_detail')

    cart_item.quantity = quantity
    cart_item.save(update_fields=['quantity'])

    messages.success(request, 'تعداد محصول بروزرسانی شد.')
    return redirect('cart_detail')