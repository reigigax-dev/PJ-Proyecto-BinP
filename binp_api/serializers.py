from django.db import transaction
from django.contrib.auth.models import Group, Permission
from rest_framework import serializers
from .models import (
    User, Worker,
    Item, Loan, LoanItems,
    Vault, Inventory,
    Schedule,
)
from datetime import datetime, timezone



# WORKER SERIALIZER [LIST - CREATE - EDIT - DESTROY]
class WorkerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Worker
        fields = (
            'id',
            'rut',
            'first_names',
            'last_names',
            'email',
            'program',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'rut': {'help_text': 'Ingresar solo los digitos del rut, y (K segun corresponda), sin puntos ni guion'},
            'first_names': {'help_text': 'Ingresar los nombres del Funcionario [Limite de 250 caracteres]'},
            'last_names': {'help_text': 'Ingresar los apellidos del Funcionario [Limite de 250 caracteres]'},
            'email': {'help_text': 'Correo correspondiente del Funcionario, los dominios permitidos son [`Por definir`]'},
            'program': {'help_text': 'Programa/s asignado/s al Funcionario'},
        }



# USER SERIALIZER [LIST - CREATE]
class UserListCreateSerializer(serializers.ModelSerializer):
    user_permissions = serializers.PrimaryKeyRelatedField(
        many=True, required=False,
        read_only=True,
        help_text='Permisos asignados que presentara la cuenta',
    )
    groups = serializers.PrimaryKeyRelatedField(
        many=True, required=False,
        read_only=True,
        help_text='Grupos asociados a la cuenta',
    )
    class Meta:
        model = User
        fields = (
            'id',
            'worker_fk',
            'email',
            'password',
            # 'is_superuser',
            'groups',
            'user_permissions',
            'is_staff',
            'is_active',
            'configuration',
            'last_login',
            'date_joined',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'last_login': {'read_only': True},
            'date_joined': {'read_only': True},
            'is_staff': {'read_only': True},
            'is_active': {'read_only': True},

            'worker_fk': {'help_text': 'Asociar Funcionario a la cuenta'},
            'email': {'help_text': 'Email debe ser correspondiente del funcionario asociado, los dominios permitidos son [`Sin definir`]'},
            'password': {
                'write_only': True,
                'style': {'input_type': 'password'},
                'help_text': 'Contraseña de acceso a la cuenta, necesita de ser una contraseña de al menos 8 a 12 caracteres de largo...',
            },
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

# USER SERIALIZER [EDIT - DESTROY]
class UserUpdateDestroySerializer(serializers.ModelSerializer):
    user_permissions = serializers.PrimaryKeyRelatedField(
        many=True, required=False,
        queryset=Permission.objects.select_related('content_type'),
        help_text='Permisos asignados que presentara la cuenta'
    )
    groups = serializers.PrimaryKeyRelatedField(
        many=True, required=False,
        queryset=Group.objects.all(),
        help_text='Grupos asociados a la cuenta'
    )
    class Meta:
        model = User
        fields = (
            'id',
            'worker_fk',
            'email',
            'password',
            # 'is_superuser',
            'groups',
            'user_permissions',
            'is_staff',
            'is_active',
            'configuration',
            'last_login',
            'date_joined',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'last_login': {'read_only': True},
            'date_joined': {'read_only': True},

            'worker_fk': {'help_text': 'Funcionario asociado a la cuenta'},
            'email': {'help_text': 'Email debe ser correspondiente del funcionario asociado, los dominios permitidos son [`Sin definir`]'},
            'password': {
                'style': {'input_type': 'password'},
                'help_text': 'Contraseña de acceso a la cuenta, necesita de ser una contraseña de al menos 8 a 12 caracteres de largo...',
            },
            'is_staff': {'help_text': 'Indica si el usuario es Administrador'},
            'is_active': {'help_text': 'Indica el estado de la cuenta Habilitado/Deshabilitado'},
        }

    def update(self, instance, validated_data):
        instance.set_password(validated_data['password'])
        instance.save()
        return instance



# ITEM SERIALIZER [LIST - CREATE - EDIT - DESTROY]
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
        extra_kwargs = {
            'id': {'read_only': True},
            'date_registered': {'read_only': True},

            'name': {'help_text': 'Nombre del Item'},
            'type': {'help_text': 'Categoria de clasificacion del Item'},
            'condition': {'help_text': 'Condicion en el que se encuentra el Item'},
            'status': {'help_text': 'Estado en el que esta el Item'},
            'amount': {'help_text': 'Cantidad de items'},
            'description': {'help_text': 'Descripcion de las utilidades, fallas, uso y datos del Item en cuestion'},
        }



# LOANITEMS SERIALIZER [LIST - CREATE]
class LoanItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanItems
        fields = (
            'id',
            'loan_fk',
            'item_fk',
            'item_amount',
            'message',
            'loan_return',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'loan_return': {'help_text': 'Fecha y hora en la cual se devolvera el Item'},
            'item_amount': {'help_text': 'Cantidad a solicitar'},
            'message': {'help_text': 'Informacion acerca del motivo para solicitar este Item'},
            'item_fk': {'help_text': 'Item a solicitar'},
            'loan_fk': {'help_text': 'Prestamo asociado'},
        }

# LOANITEMS SERIALIZER [EDIT - DESTROY]
# dasdsd



# TODO
# LOAN SERIALIZER [LIST - CREATE]
class LoanSerializer(serializers.ModelSerializer):
    loan_items = serializers.PrimaryKeyRelatedField(
        many=True, required=True,
        queryset=Item.objects.all(),
    )
    class Meta:
        model = Loan
        fields = (
            'id',
            'user_fk',
            'loan_motive',
            'borrower_fk',
            'total_item_amount',
            'loan_items',
            'loan_creation',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'loan_creation': {'read_only': True},

            'total_item_amount': {},
            'loan_motive': {},
            'user_fk': {},
            'borrower_fk': {},
        }

# LOAN SERIALIZER [EDIT - DESTROY]

# USER SERIALIZER [LIST - CREATE]
# USER SERIALIZER [EDIT - DESTROY]

# USER SERIALIZER [LIST - CREATE]
# USER SERIALIZER [EDIT - DESTROY]

# USER SERIALIZER [LIST - CREATE]
# USER SERIALIZER [EDIT - DESTROY]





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