from django.contrib import admin
from django.urls import path, include, re_path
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

    # Acceso a la documentacion de los endpoints de la API
    path('schema/', SpectacularSwaggerView.as_view(), name='schema-swagger'),
    path('schema/download/', SpectacularAPIView.as_view(), name='schema'),
    # UI Opcional (no se visualiza):
    #path('schema/redoc/', SpectacularRedocView.as_view(), name='schema-redoc'),

    # Acceso de reutas de otras aplicaciones
    path('api/v1/', include('binp_api.urls')),
]
