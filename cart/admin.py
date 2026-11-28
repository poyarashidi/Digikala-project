from django.contrib import admin
from .models import CartItem
# Register your models here.




@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product', 'quantity')
    list_filter = ('customer',)
    search_fields = ('product__name',)