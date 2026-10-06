from django.urls import path
from .views import QRScanProccesing

urlpatterns = [
    path('procesar_qr/', QRScanProccesing.as_view(), name='api_procesar_qr'),
]