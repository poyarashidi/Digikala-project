from django import forms
from django.contrib.auth.models import User
from .models import CustomerProfile
from django.contrib.auth.forms import UserCreationForm


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False)
    phone = forms.CharField(max_length=11)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'phone', 'email']

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if CustomerProfile.objects.filter(phone=phone).exists():
            raise forms.ValidationError('این شماره تلفن قبلاً ثبت شده است.')

        return phone
