from django.contrib import admin
from django.urls import path, include, re_path


urlpatterns = [
    # Acceso a panel de administracion de Django
    path('admin/', admin.site.urls),

    # Acceso al endpoint de silk
    path('silk/', include('silk.urls', namespace='silk')),

    # Acceso de reutas de otras aplicaciones
    path('api/v1/', include('binp_api.urls')),
]
