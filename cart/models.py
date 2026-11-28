from django.db import models
from accounts.models import CustomerProfile
from stores.models import Product
# Create your models here.


class CartItem(models.Model):
    customer = models.ForeignKey(CustomerProfile,
                                 on_delete=models.CASCADE,
                                 related_name='cart_item',
                                 verbose_name='مشتری ')
    product = models.ForeignKey(Product,
                                on_delete=models.CASCADE,
                                related_name='product',
                                verbose_name='محصول ')
    quantity = models.PositiveIntegerField(default=1, verbose_name='تعداد')

    def __str__(self) -> str:
        return f'{self.product.name} - {self.quantity}'