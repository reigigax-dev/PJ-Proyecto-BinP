from django.db import transaction
from rest_framework import serializers
from .models import (
    User, Worker,
    Item, Loan, LoanItems,
    Vault, Inventory,
    Schedule,
)
from datetime import datetime, timezone

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id',
            # 'password',
            'email',
            'is_active',
            'is_superuser',
            'is_staff',
            'date_joined',
            'last_login',
            'groups',
            'user_permissions',
        )


class WorkerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Worker
        fields = (
            'id',
            # 'rut',
            'first_names',
            'last_names',
            'email',
            'program',
        )


class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = (
            'id',
            'name',
            'type',
            'condition',
            'status',
            'amount',
            'date_registered',
            'description',
        )


class LoanSerializer(serializers.ModelSerializer):
    loan_items = ItemSerializer(many=True, read_only=True)
    class Meta:
        model = Loan
        fields = (
            'id',
            'loan_creation',
            'total_item_amount',
            'borrower',
            'loan_motive',
            'id_user',
            'loan_items',
        )


class LoanItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanItems
        fields = (
            'id',
            'loan_return',
            'item_amount',
            'message',
            'id_item',
            'id_loan',
        )


class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = (
            'id',
            'id_item',
            'id_vault',
        )


class VaultSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vault
        fields = (
            'id',
            'floor_number',
            'assigned_area',
            'physical_loaction',
            'id_schedule',
            'items',
        )


class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = (
            'id',
            'start_week_day',
            'end_week_day',
            'hour_open',
            'hour_closed',
        )



"""
EJEMPLO DE LA UTILIZACION DE SERIALIZERS PARA LA RESPUESTA DE LOS ENDPOINTS (JSON'S)
class TestSeralizer(serializers.ModelSerializer):
    # Campos creados en el JSON
    dias_creado = serializers.SerializerMethodField()

    # Metodologia o logica del dato creado
    def get_dias_creado(self, obj):
        tiempo_creado = (datetime.now(timezone.utc) - obj.creado)/(360*24)
        return tiempo_creado

    # Datos a mostrar en la respuesta de JSON
    class Meta:
        model = Test
        fields = (
            'id',
            'nombre',
            'creado',
            'dias_creado',
        )

    # Validacion de datos (al subir un registro)
    def validate_nombre(self, value):
        if 'miku' not in value:
            raise serializers.ValidationError(
                "Si no tiene 'miku' no es relevante :p"
            )
        return value


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('password', 'user_permissions', 'is_authenticated', 'get_full_name', 'orders')
        # fields = ('username', 'email', 'is_staff', 'is_superuser')


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            'name',
            'description',
            'price',
            'stock',
        )

class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name')
    product_price = serializers.DecimalField(
        source='product.price',
        max_digits=10,
        decimal_places=2,
    )

    class Meta:
        model = OrderItem
        fields = (
            'product_name',
            'product_price',
            'quantity',
            'item_subtotal',
        )

class OrderCreateSerializer(serializers.ModelSerializer):
    class OrderItemCreateSerializer(serializers.ModelSerializer):
        class Meta:
            model = OrderItem
            fields = ('product', 'quantity')

    order_id = serializers.UUIDField(read_only=True)
    items = OrderItemCreateSerializer(many=True)

    def update(self, instance, validated_data):
        with transaction.atomic():
            orderitem_data = validated_data.pop('items')
            instance = super().update(instance, validated_data)

            if orderitem_data is not None:
                instance.items.all().delete()

                for item in orderitem_data:
                    OrderItem.objects.create(order=instance, **item)
        return instance

    def create(self, validated_data):
        orderitem_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)

        for item in orderitem_data:
            OrderItem.objects.create(order=order, **item)

        return order

    class Meta:
        model = Order
        fields = (
            'order_id',
            'user',
            'status',
            'items',
        )
        extra_kwargs = {
            'user': {'read_only':True}
        }

class OrderSerializer(serializers.ModelSerializer):
    order_id = serializers.UUIDField(read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField(method_name='total')

    def total(self, obj):
        order_items = obj.items.all()
        return sum(order_item.item_subtotal for order_item in order_items)

    class Meta:
        model = Order
        fields = (
            'order_id',
            'created_at',
            'user',
            'status',
            'items',
            'total_price',
        )
"""