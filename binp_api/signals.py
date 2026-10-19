from django.dispatch import receiver
from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from .models import Product


@receiver([post_save, post_delete], sender=Product)
def invalidate_product_cache(sender, instance, **kwargs):
    # Invalida el cache almacenado cuando un producto es creado, modificado o eliminado
    print("Limpiando el cache almacenado del producto")

    # Limpiar todos los productos en cache con el prefijo 'product_list' 
    cache.delete_pattern('*product_list*')