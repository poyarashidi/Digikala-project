from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods, require_POST
from django.contrib.auth.models import Group
from django.db import transaction
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import SellerProfile, CustomerProfile
from .forms import StoreForm, ProductForm
from stores.models import Store, Product


@login_required
def seller_panel(request):
    if not SellerProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'شما به پنل فروشنده دسترسی ندارید.')
        return redirect('home')
    stores = Store.objects.filter(owner=request.user)

    return render(request, 'seller_panel.html', {'stores': stores})


@login_required
@require_POST
def became_seller(request):
    customer_group = Group.objects.get(name='Customer')

    if not request.user.groups.filter(pk=customer_group.pk).exists():
        messages.error(request, 'فقط مشتریان می‌توانند به فروشنده تبدیل شوند.')
        return redirect('home')

    with transaction.atomic():
        SellerProfile.objects.get_or_create(user=request.user)

        seller_group, created = Group.objects.get_or_create(
            name='Seller'
        )

        request.user.groups.remove(customer_group)
        request.user.groups.add(seller_group)

    messages.success(request, 'شما با موفقیت به فروشنده تبدیل شدید.')

    return redirect('seller_panel')


@login_required
@require_http_methods(['GET', 'POST'])
def create_store(request):
    if not SellerProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'شما اجازه ایجاد فروشگاه ندارید.')
        return redirect('home')

    if request.method == 'POST':
        form = StoreForm(request.POST)
        if form.is_valid():
            store = form.save(commit=False)
            store.owner = request.user
            store.save()
            messages.success(request, 'فروشگاه شما با موفقیت ایجاد شد.')
            return redirect('seller_panel')
    else:
        form = StoreForm()
    return render(request, 'create_store.html', {'form': form})


def store_list(request):
    stores = Store.objects.all()
    return render(request, 'stores.html', {'stores': stores})


def store_detail(request, store_id):
    store = get_object_or_404(Store, id=store_id)

    if request.user == store.owner:
        products = store.products.all()
    else:
        products = store.products.filter(is_active=True)

    return render(request, 'store_detail.html', {'store': store, 'products': products})


@login_required
@require_http_methods(['GET', 'POST'])
def add_product(request, store_id):
    store = get_object_or_404(Store, id=store_id, owner=request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.store = store
            product.save()
            messages.success(request, 'محصول با موفقیت اضافه شد.')
            return redirect('store_detail', store_id=store.id)
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'store': store, 'form': form})


@login_required
@require_http_methods(['GET', 'POST'])
def edit_product(request, store_id, product_id):
    store = get_object_or_404(Store, id=store_id, owner=request.user)
    product = get_object_or_404(Product, id=product_id, store=store)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            messages.success(request, 'محصول شما با موفقیت ویرایش شد.')
            return redirect('store_detail', store_id=store.id)
    else:
        form = ProductForm(instance=product)

    return render(request, 'edit_product.html', {'form': form,'store': store,'product': product})



@login_required
@require_POST
def delete_product(request, store_id, product_id):
    store = get_object_or_404(Store, id=store_id, owner=request.user)
    product = get_object_or_404(Product, id=product_id, store=store)
    product.delete()

    messages.success(request, 'محصول شما با موفقیت حذف شد.')
    return redirect('store_detail', store_id=store.id)


@login_required
@require_POST
def toggle_product_status(request, store_id, product_id):
    store = get_object_or_404(
        Store,
        id=store_id,
        owner=request.user
    )

    product = get_object_or_404(
        Product,
        id=product_id,
        store=store
    )

    product.is_active = not product.is_active
    product.save(update_fields=['is_active'])

    if product.is_active:
        messages.success(request, 'محصول فعال شد.')
    else:
        messages.success(request, 'محصول غیرفعال شد.')

    return redirect('store_detail', store_id=store.id)