from django.contrib import admin
from django.urls import path , include
from .views import *
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', CustomerDashboard, name='CustomerDashboard'),
    path("Notifications/", include("Notifications.urls")),
    path('Orders/',include('Orders.urls')),
    path('Products/',include('Products.urls')),
    path('profile/update/', update_profile, name='update_profile'),
    path('profile/change-password/', change_password, name='change_password'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)