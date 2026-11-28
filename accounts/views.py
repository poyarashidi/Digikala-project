from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.models import Group
from django.db import transaction
from django.contrib.auth.decorators import login_required
from stores.models import Product
from .forms import *


# Create your views here.
def user_home(request):
    products = Product.objects.filter(is_active=True).select_related('store')[:8]
    return render(request, 'home.html', {'products': products})


def user_signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                CustomerProfile.objects.create(
                    user=user,
                    phone=form.cleaned_data['phone']
                )
                customer_group, created = Group.objects.get_or_create(
                    name='Customer'
                )
                user.groups.add(customer_group)
            messages.success(request, 'ثبت نام شما با موفقیت انجام شد')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})


class UserLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True
    next_page = 'home'


class UserLogoutView(LogoutView):
    next_page = 'login'


@login_required
def customer_panel(request):
    customer = CustomerProfile.objects.get(user=request.user)
    return render(request, 'customer_panel.html', {'customer': customer})
