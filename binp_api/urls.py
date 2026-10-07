from django.urls import path
from rest_framework_simplejwt.views import (    # Importacion de Funciones como vista para la API
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (                            # Importacion de Funciones como vista de la API del archivo de 'views.py'
    QRScanProccesing,
    UserAccountAPIView,
)

urlpatterns = [
    # Procesos de Cuentas
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),    # Obtencion de token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh' ),

    path('perfil/', UserAccountAPIView.as_view(), name='api_perfil'),

    # Procesos
    path('procesar_qr/', QRScanProccesing.as_view(), name='api_procesar_qr'),
]