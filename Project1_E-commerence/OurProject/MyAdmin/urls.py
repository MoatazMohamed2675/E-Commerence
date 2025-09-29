from django.contrib import admin
from django.urls import path , include
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', AdminDashboard, name='AdminDashboard'),

    path('view-users/', view_users, name='view_users'),
    path("add-user/", add_user, name="add_user"),
    path("delete-user/<int:user_id>/", delete_user, name="delete_user"),
    path("update-user/<int:user_id>/", update_user, name="update_user"),
    path('logout/', AdminLogout, name='AdminLogout'),
    path('products/', include('Products.urls')),    
    path('add-product/', add_product, name='add_product'),
    path('delete-product/<int:product_id>/', delete_product, name='delete_product'),
    path('update-product/<int:product_id>/', update_product, name='update_product'),
    path('Customer/', include('Customer.urls')),
    path('Notifications/', include('Notifications.urls')),
    path("send-notification/", send_notification, name="send_notification"),
    path("delete-notification/<int:notification_id>/", delete_notification, name="delete_notification"),
    path('Orders/',include('Orders.urls')),
    path("ViewOrders/", view_ordersA,name='view_ordersA'),
    path('orders/delete/<int:order_id>/',delete_order, name='delete_order'),
    path('orders/edit-status/<int:order_id>/', edit_order_status, name='edit_order_status'),
]    

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)