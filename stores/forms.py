from django import forms
from .models import Store, Product


class StoreForm(forms.ModelForm):
    class Meta:
        model = Store
        fields = ['name', 'description']
        labels = {
            'name': 'نام فروشگاه',
            'description': 'توضیحات فروشگاه'
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'image']
        labels = {
            'name': 'نام محصول',
            'price': 'قیمت محصول',
            'description': 'توضیحات محصول',
            'image': 'تصویر محصول'
        }

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError('قیمت محصول باید بیشتر از صفر باشد.')

        return price