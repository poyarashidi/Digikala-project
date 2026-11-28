from django.urls import path
from .views import *


urlpatterns = [
    path('', user_home, name='home'),
    path('signup/', user_signup_view, name='signup'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('customer/', customer_panel, name='customer_panel'),

]