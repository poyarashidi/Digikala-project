from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class Store(models.Model):
    name = models.CharField(max_length=50, verbose_name='نام فروشگاه')
    owner = models.ForeignKey(User,
                              on_delete=models.CASCADE,
                              related_name='store',
                              verbose_name='صاحب فروشگاه')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='موجودی فروشگاه')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'فروشگاه'
        verbose_name_plural = 'فروشگاه ها'

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='products', verbose_name='فروشگاه')
    name = models.CharField(max_length=200, verbose_name='نام محصول')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='قیمت')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name='تصویر محصول')
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'

    def __str__(self) -> str:
        return self.name
