from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import *


urlpatterns = [
    path('', store_list, name='stores'),
    path('became_seller/', became_seller, name='became_seller'),
    path('create/', create_store, name='create_store'),
    path('seller/', seller_panel, name='seller_panel'),
    path('<int:store_id>/', store_detail, name='store_detail'),
    path('<int:store_id>/add_product/', add_product, name='add_product'),
    path('<int:store_id>/edit_product/<int:product_id>', edit_product, name='edit_product'),
    path('<int:store_id>/delete_product/<int:product_id>', delete_product, name='delete_product'),
    path('<int:store_id>/toggle_product_status/<int:product_id>', toggle_product_status, name='toggle_product_status'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
