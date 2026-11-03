from django.db import models
from django.utils import timezone
from django.contrib.auth.models import UserManager, AbstractBaseUser, PermissionsMixin


# Modificacion de la logica de creacion de USUARIOS y SUPERUSUARIOS:
#       Esta personalizacion permite verificar que datos requiere un usuario
#       o super usuario al ser creado  

class CustomUserManager(UserManager):
    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('Email invalido')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self._create_user(email, password, **extra_fields)




# TABLA DE HORARIO (22-10)
#  REQUERIDOS:
#  - id*                (generado automaticamente)
#  - dia_inicio_semana  (start_week_day)
#  - dia_termino_semana (end_week_day)
#  - hora_apertura      (hour_open)
#  - hora_cierre        (hour_closed)

class Schedule(models.Model):
    class WeekDayChoice(models.TextChoices):
        MONDAY = 'Lunes'
        TUESDAY = 'Martes'
        WEDNESDAY = 'Miercoles'
        THURSDAY = 'Jueves'
        FRIDAY = 'Viernes'
        SATURDAY = 'Sabado'
        SUNDAY = 'Domingo'

    # Requeridos
    start_week_day = models.CharField(
        blank=False,
        null=False,
        max_length=10,
        choices=WeekDayChoice.choices,
        default=WeekDayChoice.MONDAY,
    )
    end_week_day = models.CharField(
        blank=False,
        null=False,
        max_length=10,
        choices=WeekDayChoice.choices,
        default=WeekDayChoice.FRIDAY,
    )
    hour_open = models.TimeField(blank=False, null= False)
    hour_closed = models.TimeField(blank=False, null=False)


# TABLA DE ITEM (20-10)
#  REQUERIDOS:
#  - id*              (generado automaticamente)
#  - nombre*          (name)
#  - tipo*            (type)
#  - condicion*       (condition)
#  - estado*          (status)
#  - cantidad*        (amount)
#  - fecha_ingresado* (date_registered)
#
#  OPCIONALES:
#  - descripcion      (description)

class Item(models.Model):
    class StatusChoice(models.TextChoices):
        ON_LOAN = 'En Prestamo',
        AVAILABLE = 'Disponible',
        UNAVAILABLE = 'Agotado',

    class ConditionChoice(models.TextChoices):
        BAD = 'Mal',
        REGULAR = 'Regular',
        GOOD = 'Buen',
        VERY_GOOD = 'Muy buen',
        EXCELENT = 'Exelente',
    
    # Requeridos
    name = models.CharField(null=False, blank=False, max_length=250)
    type = models.CharField(null=False, blank=False, max_length=150)
    condition = models.CharField(
        null=False,
        blank=False,
        choices=ConditionChoice.choices,
        default=ConditionChoice.GOOD,
        max_length=10
    )
    status = models.CharField(
        null=False,
        blank=False,
        choices=StatusChoice.choices,
        default=StatusChoice.AVAILABLE,
        max_length=150
    )
    amount = models.PositiveSmallIntegerField(null=False, blank=False, default=1)
    date_registered = models.DateTimeField(blank=False, null=False, default=timezone.now)

    # Opcionales
    description = models.CharField(null=True, blank=True, max_length=500)


# TABLA DE BODEGA (26-10)
#  REQUERIDOS:
#  - id*                (generado automaticamente)
#  - n_piso*            (floor_number)
#  - area_asignada*     (assigned_area)
#  - ubicacion_fisica*  (physical_location)
#  
#  OPCIONALES:
#  - id_horario         (foreginkey de tabla)

class Vault(models.Model):
    # Requeridos
    floor_number = models.SmallIntegerField(null=False, blank=False)
    assigned_area = models.CharField(null=False, max_length=250)
    physical_loaction = models.CharField(null=False, max_length=350)

    # Asocioacion de Muchos a Muchos
    items = models.ManyToManyField(Item, through='Inventory')

    # Foreign Keys (PK de tablas relacionadas)
    schedule_fk = models.ForeignKey(
        Schedule,
        null=True,
        on_delete=models.CASCADE,
    )


# TABLA DE INVENTARIO (26-10)
#  REQUERIDOS:
#  - id*              (generado automaticamente)
#  - id_item*         (foreignkey de tabla)
#  - id_bodega*       (foreignkey de tabla)

class Inventory(models.Model):
    # Requeridos
    # Foreign Key (PK de tabas relacionadas)
    item_fk = models.ForeignKey(Item, on_delete=models.CASCADE)
    vault_fk = models.ForeignKey(Vault, on_delete=models.CASCADE)


# TABLA DE FUNCIONARIO (20-10)
#  REQUERIDOS:
#  - id*              (generado automaticamente)
#  - rut*             (rut)
#  - nombres*         (first_names)
#  - apellidos*       (last_names)
#  - correo*          (email)
#  - programa*        (program)
#  
#  OPCIONALES:
#  - id_basededatos   (foreignkey de tabla)

class Worker(models.Model):
    # Requeridos
    rut = models.CharField(blank=False, null=False, max_length=9)
    first_names = models.CharField(blank=False, null=False, max_length=250)
    last_names = models.CharField(blank=False, null=False, max_length=250)
    email = models.CharField(blank=False, null=False, max_length=350)
    program = models.CharField(blank=False, null=False, max_length=200)

    # Opcionales
    # Foreign Key (PK de tablas relacionadas)
    # database_fk = models.ForeignKey(DataBase, on_delete=models.CASCADE)


# TABLA DE CUNETA (Tabla 'User' personalizada - 02-11)
#  REQUERIDOS:
#  - id*                        (generado automaticamente)
#  - contraseña*                (agregada automaticamente)
#  - correo*                    (email)
#  - es_superusuario*           (is_superuser)
#  - es_admin*                  (is_staff)
#  - esta_activo*               (is_active)
#  - fecha_creado*              (date_joined)
#  - id_worker                  (foreignkey de tabla)
#  - id_user_auth_groups        (foreignkey de tabla)
#  - id_user_auth_permissions   (foreignkey de tabla)
#  
#  OPCIONALES:
#  - ultima_sesion              (last_login)
#  - configuracion              (configuration)

class User(AbstractBaseUser, PermissionsMixin):
    # Requeridos
    email = models.EmailField(blank=False, null=False, unique=True)
    is_superuser = models.BooleanField(blank=False, null=False, default=False)
    is_staff = models.BooleanField(blank=False, null=False, default=False)
    is_active = models.BooleanField(blank=False, null=False, default=True)
    date_joined = models.DateTimeField(blank=False, null=False, default=timezone.now)
    # Foreign Keys (PK de tablas relacionadas)
    worker_fk = models.ForeignKey(Worker, on_delete=models.CASCADE, blank=True, null=False)

    # Opcionales
    last_login = models.DateTimeField(blank=True, null=True)
    configuration = models.CharField(blank=True, null=True, max_length=500)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    EMAIL_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def get_full_name(self):
        return self.email
    
    def get_short_name(self):
        return self.email.split('@')[0]


# TABLA DE PRESTAMO (02-11)
#  REQUERIDOS:
#  - id*                    (generado automaticamente)
#  - creacion_prestamo*     (loan_creation)
#  - cantidad_total_items*  (total_item_amount)
#  - prestatario*           (borrower)
#  - id_funcionario*        (foreignkey de tabla)
# 
#  OPCIONALES:
#  - motivo_prestamo       (loan_motive)

class Loan(models.Model):
    # Requeridos
    loan_creation = models.DateTimeField(blank=False, null=False, default=timezone.now)
    total_item_amount = models.PositiveSmallIntegerField(blank=False, null=False)

    # Asocioacion de Muchos a Muchos
    loan_items = models.ManyToManyField(Item, through='LoanItems')

    # Foreign Key (ID de las tablas relacionadas)
    user_fk = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_fk')
    borrower_fk = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrower_fk')

    # Opcionales
    loan_motive = models.CharField(blank=True, null=True, max_length=500)


# TABLA DE ITEMS DE PRESTAMO (26-10)
#  REQUERIDOS:
#  - id*                (generado automaticamente)
#  - retorno_item*      (loan_return)
#  - cantidad_items*    (item_amount)
#  - id_item*           (foreignkey de tabla)
#  
#  OPCIONALES:
#  - mensaje            (message)

class LoanItems(models.Model):
    # Requeridos
    loan_return = models.DateTimeField(blank=False, null=False)
    item_amount = models.PositiveSmallIntegerField(blank=False, null=False)

    # Foreign Key (ID de las tablas relacionadas)
    item_fk = models.ForeignKey(Item, on_delete=models.CASCADE)
    loan_fk = models.ForeignKey(Loan, on_delete=models.CASCADE)

    # Opcionales
    message = models.CharField(blank=True, null=True, max_length=500)




"""
MODELOS DE LAS BASE DE DATOS
# Tablas de TESTING
class User(AbstractUser):
    pass


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    @property
    def in_stock(self):
        return self.stock > 0
    
    def __str__(self):
        return self.name
    

class Order(models.Model):
    class StatusChoices(models.TextChoices):
        PENDING = 'Pending'
        CONFIRMED = 'Confirmed'
        CANCELLED = 'Cancelled'

    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10,
        choices=StatusChoices.choices,
        default=StatusChoices.PENDING
    )

    products = models.ManyToManyField(Product, through="OrderItem", related_name='orders')

    def __str__(self):
        return f"Order {self.order_id } by {self.user.username}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    @property
    def item_subtotal(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return f"{self.quantity} x {self.product.name} in Order {self.order.order_id}"
"""