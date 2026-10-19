from django.contrib import admin
from django.urls import path, include, re_path
#from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,)
from drf_spectacular.views import (
    SpectacularAPIView,
#   SpectacularRedocView,
    SpectacularSwaggerView,
)

urlpatterns = [
    # Acceso a panel de administracion de Django
    path('admin/', admin.site.urls),

    # Acceso al endpoint de silk
    path('silk/', include('silk.urls', namespace='silk')),

    # Acceso a endpoints de sesion por token
    #path('api/v1/token/', TokenObtainPairView.as_view(), name='token_obtain'),
    #path('api/v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Acceso a la documentacion de los endpoints de la API
    path('api/v1/schema/', SpectacularSwaggerView.as_view(), name='schema-swagger'),
    path('api/v1/schema/download/', SpectacularAPIView.as_view(), name='schema'),
    # UI Opcional (no se visualiza):
    #path('api/v1/schema/redoc/', SpectacularRedocView.as_view(), name='schema-redoc'),

    # Acceso de reutas de otras aplicaciones
    path('api/v1/', include('binp_api.urls')),

    # Acceso a urls de djoser (manejo de tokens para sistema de cuentas)
    re_path(r'^auth/', include('djoser.urls')),
    #re_path(r'^auth/', include('djoser.urls.authtoken')),
    re_path(r'^auth/', include('djoser.urls.jwt')),
]
