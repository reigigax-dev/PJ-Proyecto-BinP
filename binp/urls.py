from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Acceso de reutas de otras aplicaciones
    path('api/v1/', include('binp_api.urls')),
    path('', include('binp_front.urls')),
]
