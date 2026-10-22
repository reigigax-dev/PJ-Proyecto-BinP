from django.contrib import admin
from .models import User, Vault, Item, ItemLoan, Inventory, Schedule, Worker

# Modelos (tablas) las cuales se pueden visualizar en el panel de Admin
admin.site.register(User)
admin.site.register(Vault)
admin.site.register(Item)
admin.site.register(Inventory)
admin.site.register(ItemLoan)
admin.site.register(Schedule)
admin.site.register(Worker)
