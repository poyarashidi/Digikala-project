from django import forms


class PaymentForm(forms.Form):
    amount = forms.DecimalField(
        label='مبلغ پرداخت',
        max_digits=12,
        decimal_places=2,
        min_value=1,
        widget=forms.NumberInput(attrs={
            'placeholder': 'مبلغ مورد نظر را وارد کنید'
        })
    )