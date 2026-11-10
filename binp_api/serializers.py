from datetime import datetime, timezone
from django.db import transaction, IntegrityError
from rest_framework import serializers
from django.contrib.auth.models import Group, Permission
from .models import (
    User, Worker,
    Item, Loan, LoanItems,
    Vault, Inventory,
    Schedule,
)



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
            'email': {
                'required': False,
                'help_text': 'Email debe ser correspondiente del funcionario asociado, los dominios permitidos son [`Sin definir`]'
            },
            'password': {
                'style': {'input_type': 'password'},
                'write_only': True,
                'required': False,
                'help_text': 'Contraseña de acceso a la cuenta, necesita de ser una contraseña de al menos 8 a 12 caracteres de largo...',
            },
            'is_staff': {'help_text': 'Indica si el usuario es Administrador'},
            'is_active': {'help_text': 'Indica el estado de la cuenta Habilitado/Deshabilitado'},
        }

    @transaction.atomic
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        instance = super().update(instance, validated_data)
        if password:
            instance.set_password(password)
            instance.save(update_fields=['password'])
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



# LOANITEMS SERIALIZER [LIST - CREATE - EDIT - DESTROY]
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



# CUSTOM SERIALIZERS [LOAN]
#   Informacion que se mostrara en el listado de LOAN
class CustomLoanItemsSerializerLoan(serializers.ModelSerializer):
    item_name = serializers.CharField(source='item_fk.name', read_only=True)
    class Meta:
        model = LoanItems
        fields = (
            'item_fk',
            'item_name',
            'item_amount',
            'message',
            'loan_return',
        )
        extra_kwargs = {
            'item_fk': {'help_text': 'Item a solicitar'},
            'item_amount': {'min_value': 1, 'help_text': 'Cantidad a solicitar'},
            'loan_return': {'help_text': 'Fecha y hora en la cual se devolvera el Item'},
            'message': {'required': False, 'help_text': 'Informacion acerca del motivo para solicitar este Item'},
        }



# LOAN SERIALIZER [LIST]
class LoanListSerializer(serializers.ModelSerializer):
    loan_items = CustomLoanItemsSerializerLoan(
        many=True, read_only=True,
        source='loanitems_set'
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
            'total_item_amount': {'read_only': True},
            'loan_motive': {'read_only': True},
            'user_fk': {'read_only': True},
            'borrower_fk': {'read_only': True},
        }

# LOAN SERIALIZER [CREATE - UPDATE - DESTROY]
class LoanCreateUpdateDestroySerializer(serializers.ModelSerializer):
    loan_items = CustomLoanItemsSerializerLoan(
        many=True,
        source='loanitems_set'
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
            'total_item_amount': {'read_only': True},
        }

    def validate_loan_items(self, value):
        if not value:
            raise serializers.ValidationError('El préstamo debe tener al menos un item.')
        item_ids = [row['item_fk'].pk for row in value]
        if len(item_ids) != len(set(item_ids)):
            raise serializers.ValidationError('Hay items repetidos en el préstamo.')
        return value

    def _save_items(self, loan, items_data):
        LoanItems.objects.bulk_create([
            LoanItems(loan_fk=loan, **row) for row in items_data
        ])
        loan.total_item_amount = sum(row['item_amount'] for row in items_data)
        loan.save(update_fields=['total_item_amount'])

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop('loanitems_set')
        loan = Loan.objects.create(total_item_amount=0, **validated_data)
        self._save_items(loan, items_data)
        return loan

    @transaction.atomic
    def update(self, instance, validated_data):
        items_data = validated_data.pop('loanitems_set', None)
        instance = super().update(instance, validated_data)
        if items_data is not None:
            instance.loanitems_set.all().delete()
            self._save_items(instance, items_data)
        return instance



# SCHEDULE SERIALIZER [LIST - CREATE - EDIT - DESTROY]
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
        extra_kwargs = {
            'id': {'read_only': True},

            'start_week_day': {'help_text': 'Dia de Inicio'},
            'end_week_day': {'help_text': 'Dia de Final'},
            'hour_open': {'help_text': 'Hora de Apertura'},
            'hour_closed': {'help_text': 'Hora de Cierre'},
        }



# VAULT SERIALIZER [LIST - CREATE - EDIT - DESTROY]
class VaultSerializer(serializers.ModelSerializer):
    hour_open = serializers.DateField(source='schedule_fk.hour_open', read_only=True)
    hour_closed = serializers.DateField(source='schedule_fk.hour_closed',  read_only=True)
    class Meta:
        model = Vault
        fields = (
            'id',
            'floor_number',
            'assigned_area',
            'physical_loaction',
            'schedule_fk',
            'hour_open',
            'hour_closed',
            'items',
        )
        extra_kwargs = {
            'id': {'read_only': True},
            'schedule_fk': {'write_only': True, 'help_text': 'Horario',},

            'floor_number': {'help_text': 'Numero de piso'},
            'assigned_area': {'help_text': 'Area a la que corresponde la Bodega'},
            'physical_loaction': {'help_text': 'Ubicacion fisica de la Bodega'},
        }



# INVENTORY SERIALIZER [LIST - CREATE - EDIT - DESTROY]
class InventorySerializer(serializers.ModelSerializer):
    item_fk = serializers.IntegerField(source='item_fk_id', min_value=1, help_text='ID del Item')
    vault_fk = serializers.IntegerField(source='vault_fk_id', min_value=1, help_text='ID de la Bodega')

    class Meta:
        model = Inventory
        fields = (
            'id',
            'item_fk',
            'vault_fk',
        )
        extra_kwargs = {
            'id': {'read_only': True},
        }

    def create(self, validated_data):
        try:
            with transaction.atomic():
                return Inventory.objects.create(**validated_data)
        except IntegrityError:
            raise serializers.ValidationError(
                {'detail': 'El item o la bodega indicados no existen.'}
            )



# 
class MyUserInfoSerializer(serializers.ModelSerializer):
    first_names = serializers.PrimaryKeyRelatedField(source='worker_fk.first_names', read_only=True)
    last_names = serializers.PrimaryKeyRelatedField(source='worker_fk.last_names', read_only=True)
    class Meta:
        model = User
        fields = (
            'email',
            'first_names',
            'last_names',
            # 'groups',
            # 'user_permissions',
            # 'is_staff',
            'is_active',
            'configuration',
            'last_login',
            #'date_joined',
        )