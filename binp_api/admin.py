from django.contrib import admin
from .models import (
    Test,
    User,
    Product,
    Order, OrderItem
)

# Register your models here.
class OrderItemInline(admin.TabularInline):
    model = OrderItem

class OrderAdmin(admin.ModelAdmin):
    inlines = [
        OrderItemInline
    ]

admin.site.register(Order, OrderAdmin)
admin.site.register(User)
admin.site.register(Test)
admin.site.register(Product)
