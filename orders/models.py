from django.db import models
from accounts.models import CustomerProfile
from stores.models import Product


# Create your models here.


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'در انتظار پرداخت'
        PAID = 'paid', 'پرداخت شده'
        CANCELLED = 'cancelled', 'لغو شده'

    customer = models.ForeignKey(CustomerProfile, on_delete=models.PROTECT, related_name='orders', verbose_name='مشتری')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='مبلغ کل')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, verbose_name='وضعیت سفارش')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت سفارش')

    def __str__(self):
        return f'سفارش {self.id} - {self.customer}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='سفارش')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='محصول')
    quantity = models.PositiveIntegerField(default=1, verbose_name='تعداد')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='قیمت هنگام خرید')

    def __str__(self):
        return f'{self.product.name} - {self.quantity}'

    @property
    def total_price(self):
        return self.price * self.quantity
