from django.db import transaction
from rest_framework import serializers
from .models import (
    User, Worker,
    Item, Loan, LoanItems,
    Vault, Inventory,
    Schedule,
)
from datetime import datetime, timezone

# GET SERIALAIZERS
class UserGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id',
            'password',
            'email',
            # 'is_superuser',
            'is_staff',
            'is_active',
            'date_joined',
            'last_login',
            'configuration',
            # 'worker_fk',
            # 'groups',
            # 'user_permissions',
        )

class WorkerGetSerializer(serializers.ModelSerializer):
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

class ItemGetSerializer(serializers.ModelSerializer):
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

class CutomItemGetSerializerForLoan(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = (
            'id',
            'name',
            'amount',
        )

class LoanGetSerializer(serializers.ModelSerializer):
    loan_items = CutomItemGetSerializerForLoan(many=True, read_only=True)
    class Meta:
        model = Loan
        fields = (
            'id',
            'loan_items',
            'loan_creation',
            'total_item_amount',
            'borrower_fk',
            'loan_motive',
            'user_fk',
        )

class LoanItemGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanItems
        fields = (
            'id',
            'loan_return',
            'item_amount',
            'message',
            'item_fk',
            'loan_fk',
        )

class InventoryGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = (
            'id',
            'item_fk',
            'vault_fk',
        )

class VaultGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vault
        fields = (
            'id',
            'floor_number',
            'assigned_area',
            'physical_loaction',
            'schedule_fk',
            'items',
        )

class ScheduleGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = (
            'id',
            'start_week_day',
            'end_week_day',
            'hour_open',
            'hour_closed',
        )



# POST SERIALIZERS
class UserPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'worker_fk',
            'email',
            'password',
            'configuration',
            # 'is_superuser',
            # 'is_staff',
            # 'is_active',
            # 'date_joined',
            # 'last_login',
            # 'groups',
            # 'user_permissions',
        )
    
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class WorkerPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Worker
        fields = (
            'rut',
            'first_names',
            'last_names',
            'email',
            'program',
        )

class ItemPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = (
            'name',
            'type',
            'condition',
            'status',
            'amount',
            'description',
        )

class LoanPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loan
        fields = (
            'loan_items',
            # 'loan_creation',
            'total_item_amount',
            'borrower_fk',
            'loan_motive',
            'user_fk',
        )

class LoanItemsPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanItems
        fields = (
            'item_fk',
            'item_amount',
            'message',
            # 'loan_fk',
            'loan_return',
        )

class InventoryPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = (
            'item_fk',
            'vault_fk',
        )

class VaultPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vault
        fields = (
            'floor_number',
            'assigned_area',
            'physical_loaction',
            'schedule_fk',
            'items',
        )

class SchedulePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = (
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