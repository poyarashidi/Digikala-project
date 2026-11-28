from django.urls import path
from .views import *

urlpatterns = [
    path('add_balance/', add_balance, name='add_balance'),

]