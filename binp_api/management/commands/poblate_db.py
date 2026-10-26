"""
Comando para poblar la base de datos con registros de prueba.

Ubicación:
    <tu_app>/management/commands/seed_data.py
    (recuerda crear __init__.py vacíos en management/ y management/commands/)

Uso:
    python manage.py seed_data
    python manage.py seed_data --clear                      # borra los datos previos antes de insertar
    python manage.py seed_data --user-email admin@mail.com  # usuario para Inventory / Loan
"""
from datetime import time, timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from ...models import Schedule, Vault, Item, Worker, User, Inventory, LoanItems, Loan


class Command(BaseCommand):
    help = "Genera registros de prueba para todas las tablas (excepto User)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Elimina los registros existentes de las tablas antes de insertar.",
        )
        parser.add_argument(
            "--user-email",
            type=str,
            default=None,
            help="Email del usuario existente a usar en Inventory y Loan.",
        )

    # ------------------------------------------------------------------ #
    def get_user(self, email):
        """Inventory y Loan requieren un User. Se usa uno existente."""
        if email:
            try:
                return User.objects.get(email=email)
            except User.DoesNotExist:
                raise CommandError(f"No existe un usuario con email '{email}'.")

        user = User.objects.filter(is_superuser=True).first() or User.objects.first()
        if user is None:
            raise CommandError(
                "No hay usuarios en la base de datos. Crea uno primero con "
                "'python manage.py createsuperuser' o indica --user-email."
            )
        return user

    # ------------------------------------------------------------------ #
    @transaction.atomic
    def handle(self, *args, **options):
        user = self.get_user(options["user_email"])
        self.stdout.write(f"Usando usuario: {user.email}")

        if options["clear"]:
            self.stdout.write(self.style.WARNING("Eliminando datos existentes..."))
            Loan.objects.all().delete()
            LoanItems.objects.all().delete()
            Inventory.objects.all().delete()
            Item.objects.all().delete()
            Worker.objects.all().delete()
            Vault.objects.all().delete()
            Schedule.objects.all().delete()

        D = Schedule.WeekDayChoice
        S = Item.StatusChoice
        C = Item.ConditionChoice
        now = timezone.now()

        # ---------------------------- SCHEDULE (10) ---------------------------- #
        schedule_data = [
            (D.MONDAY,    D.FRIDAY,    time(8, 0),   time(18, 0)),
            (D.MONDAY,    D.FRIDAY,    time(9, 0),   time(17, 30)),
            (D.MONDAY,    D.SATURDAY,  time(8, 30),  time(14, 0)),
            (D.TUESDAY,   D.THURSDAY,  time(10, 0),  time(19, 0)),
            (D.WEDNESDAY, D.FRIDAY,    time(14, 0),  time(20, 0)),
            (D.SATURDAY,  D.SUNDAY,    time(9, 0),   time(13, 0)),
            (D.MONDAY,    D.WEDNESDAY, time(7, 30),  time(15, 30)),
            (D.THURSDAY,  D.SATURDAY,  time(11, 0),  time(21, 0)),
            (D.MONDAY,    D.SUNDAY,    time(8, 0),   time(22, 0)),
            (D.TUESDAY,   D.FRIDAY,    time(8, 15),  time(16, 45)),
        ]
        schedules = Schedule.objects.bulk_create([
            Schedule(start_week_day=s, end_week_day=e, hour_open=o, hour_closed=c)
            for s, e, o, c in schedule_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(schedules)} horarios"))

        # ------------------------------ VAULT (12) ------------------------------ #
        # (piso, área asignada, ubicación física, índice de horario o None)
        vault_data = [
            (-1, "Bodega Central",           "Subterráneo, Edificio A, sala B-101",          0),
            (1,  "Informática y Tecnología", "Primer piso, Edificio A, sala 105",            1),
            (2,  "Laboratorio de Ciencias",  "Segundo piso, Edificio B, sala 210",           3),
            (1,  "Audiovisual",              "Primer piso, Edificio C, junto a auditorio",   2),
            (3,  "Administración",           "Tercer piso, Edificio A, oficina 302",         4),
            (0,  "Deportes",                 "Gimnasio, Edificio D, bodega lateral",         5),
            (2,  "Biblioteca",               "Segundo piso, Edificio C, sala 201",           None),
            (-2, "Archivo Histórico",        "Subterráneo 2, Edificio A, sala B-205",        6),
            (4,  "Laboratorio de Química",   "Cuarto piso, Edificio B, sala 410",            9),
            (1,  "Mantención",               "Primer piso, Edificio E, taller 3",            7),
            (3,  "Laboratorio de Redes",     "Tercer piso, Edificio A, sala 315",            8),
            (0,  "Eventos y Extensión",      "Planta baja, Edificio C, bodega del hall",     None),
        ]
        vaults = Vault.objects.bulk_create([
            Vault(
                floor_number=f,
                assigned_area=a,
                physical_loaction=l,
                id_schedule=schedules[s] if s is not None else None,
            )
            for f, a, l, s in vault_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(vaults)} bodegas"))

        # ------------------------------ ITEM (15) ------------------------------- #
        # (nombre, tipo, condición, estado, cantidad, días desde registro, descripción)
        item_data = [
            ("Notebook Lenovo ThinkPad E14",   "Computación",  C.VERY_GOOD, S.AVAILABLE,   10, 120, "Intel i5, 16GB RAM, 512GB SSD"),
            ("Proyector Epson PowerLite",      "Audiovisual",  C.GOOD,      S.ON_LOAN,     4,  200, "3600 lúmenes, incluye cable HDMI"),
            ("Microscopio óptico",             "Laboratorio",  C.EXCELENT,  S.AVAILABLE,   8,  60,  "Aumento 40x-1000x"),
            ("Cámara Canon EOS Rebel T7",      "Audiovisual",  C.REGULAR,   S.ON_LOAN,     3,  300, "Incluye lente 18-55mm y batería extra"),
            ("Extensión eléctrica 10m",        "Electricidad", C.GOOD,      S.AVAILABLE,   15, 90,  None),
            ("Balón de fútbol N°5",            "Deportes",     C.BAD,       S.UNAVAILABLE, 1,  400, "Requiere reposición"),
            ("Tablet Samsung Galaxy Tab A8",   "Computación",  C.VERY_GOOD, S.AVAILABLE,   6,  30,  "64GB, con funda protectora"),
            ("Parlante Bluetooth JBL",         "Audiovisual",  C.GOOD,      S.AVAILABLE,   5,  75,  None),
            ("Router Cisco RV340",             "Redes",        C.EXCELENT,  S.AVAILABLE,   4,  45,  "Router VPN doble WAN"),
            ("Kit de vasos precipitados",      "Laboratorio",  C.GOOD,      S.AVAILABLE,   20, 150, "Set de 5 vasos de 50ml a 1000ml"),
            ("Taladro percutor Bosch",         "Herramientas", C.REGULAR,   S.ON_LOAN,     2,  250, "Incluye maletín y set de brocas"),
            ("Micrófono inalámbrico Shure",    "Audiovisual",  C.VERY_GOOD, S.AVAILABLE,   6,  100, "Receptor y 2 micrófonos de mano"),
            ("Silla plegable",                 "Mobiliario",   C.GOOD,      S.AVAILABLE,   50, 365, "Para eventos y actividades"),
            ("Monitor Dell 24\"",              "Computación",  C.VERY_GOOD, S.AVAILABLE,   12, 20,  "Full HD, entrada HDMI y DisplayPort"),
            ("Mancuernas 5kg (par)",           "Deportes",     C.REGULAR,   S.UNAVAILABLE, 2,  500, "Desgaste en el agarre"),
        ]
        items = Item.objects.bulk_create([
            Item(
                name=n, type=t, condition=c, status=s, amount=a,
                date_registered=now - timedelta(days=d), description=desc,
            )
            for n, t, c, s, a, d, desc in item_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(items)} ítems"))

        # ----------------------------- WORKER (12) ------------------------------ #
        # RUT sin puntos ni guion (max_length=9)
        worker_data = [
            ("123456785", "María José",      "González Pérez",    "maria.gonzalez@institucion.cl",   "Ingeniería Informática"),
            ("98765432K", "Juan Pablo",      "Muñoz Soto",        "juan.munoz@institucion.cl",       "Administración"),
            ("156789012", "Camila Andrea",   "Rojas Fuentes",     "camila.rojas@institucion.cl",     "Biología"),
            ("176543218", "Felipe Ignacio",  "Díaz Contreras",    "felipe.diaz@institucion.cl",      "Comunicación Audiovisual"),
            ("189012345", "Valentina",       "Silva Morales",     "valentina.silva@institucion.cl",  "Educación Física"),
            ("143210987", "Diego Alonso",    "Torres Herrera",    "diego.torres@institucion.cl",     "Ingeniería Civil"),
            ("201234567", "Francisca",       "Reyes Castillo",    "francisca.reyes@institucion.cl",  "Psicología"),
            ("165432109", "Tomás Andrés",    "Vargas Núñez",      "tomas.vargas@institucion.cl",     "Química y Farmacia"),
            ("192837465", "Javiera Paz",     "Espinoza Araya",    "javiera.espinoza@institucion.cl", "Ingeniería en Redes"),
            ("134567892", "Ricardo Esteban", "Fernández Lagos",   "ricardo.fernandez@institucion.cl","Mantención"),
            ("208765431", "Catalina Sofía",  "Pizarro Bravo",     "catalina.pizarro@institucion.cl", "Trabajo Social"),
            ("17890123K", "Sebastián",       "Carrasco Olivares", "sebastian.carrasco@institucion.cl","Extensión Universitaria"),
        ]
        workers = Worker.objects.bulk_create([
            Worker(rut=r, first_names=fn, last_names=ln, email=e, program=p)
            for r, fn, ln, e, p in worker_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(workers)} funcionarios"))

        # --------------------------- INVENTORY (15) ----------------------------- #
        # (índice de ítem, índice de bodega) — un registro por ítem
        inventory_map = [
            (0, 1), (1, 3), (2, 2), (3, 3), (4, 0), (5, 5), (6, 1), (7, 3),
            (8, 10), (9, 8), (10, 9), (11, 11), (12, 11), (13, 1), (14, 5),
        ]
        inventories = Inventory.objects.bulk_create([
            Inventory(id_item=items[i], id_vault=vaults[v], id_user=user)
            for i, v in inventory_map
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(inventories)} registros de inventario"))

        # --------------------------- LOAN ITEMS (12) ---------------------------- #
        # (índice de ítem, cantidad, días hasta la devolución [negativo = ya pasó], mensaje)
        loan_items_data = [
            (0,  2, -3,  "Devuelto en buen estado"),
            (1,  1,  5,  None),
            (2,  4,  1,  "Uso en práctica de laboratorio"),
            (3,  1,  6,  "Revisar batería al devolver"),
            (4,  3, -14, None),
            (6,  2,  3,  None),
            (7,  1,  2,  "Para actividad de bienvenida"),
            (8,  1,  10, "Configuración de laboratorio de redes"),
            (9,  5,  4,  None),
            (10, 1, -1,  "Devolución atrasada"),
            (11, 2,  7,  "Evento en auditorio"),
            (12, 30, 1,  "Ceremonia de titulación"),
        ]
        loan_items = LoanItems.objects.bulk_create([
            LoanItems(
                id_item=items[i],
                item_amount=amount,
                loan_return=now + timedelta(days=days),
                message=msg,
            )
            for i, amount, days, msg in loan_items_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(loan_items)} ítems de préstamo"))

        # ------------------------------ LOAN (12) ------------------------------- #
        # Cada préstamo se arma a partir de un registro de LoanItems.
        # (índice de LoanItems, índice de funcionario, días desde creación, motivo)
        loan_data = [
            (0,  0,  10, "Clases de programación"),
            (1,  1,  2,  "Presentación de resultados trimestrales"),
            (2,  2,  7,  "Práctica de microbiología"),
            (3,  3,  1,  "Grabación de material audiovisual"),
            (4,  5,  15, None),
            (5,  6,  4,  "Talleres de apoyo psicológico"),
            (6,  4,  0,  None),
            (7,  8,  3,  "Montaje de laboratorio de redes"),
            (8,  7,  5,  "Práctica de química general"),
            (9,  9,  8,  "Reparaciones en sala 302"),
            (10, 11, 1,  "Seminario de extensión"),
            (11, 10, 2,  "Ceremonia de titulación"),
        ]
        loans = Loan.objects.bulk_create([
            Loan(
                loan_creation=now - timedelta(days=days),
                total_item_amount=loan_items[li].item_amount,
                id_loan_items=loan_items[li].id_item,  # el FK actual apunta a Item
                id_user=user,
                id_worker=workers[w],
                loan_motive=motive,
            )
            for li, w, days, motive in loan_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(loans)} préstamos"))

        self.stdout.write(self.style.SUCCESS("\nDatos de prueba generados correctamente."))