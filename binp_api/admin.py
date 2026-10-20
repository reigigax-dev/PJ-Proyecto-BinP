from django.contrib import admin
from .models import User

# Modelos (tablas) las cuales se pueden visualizar en el panel de Admin
admin.site.register(User)
