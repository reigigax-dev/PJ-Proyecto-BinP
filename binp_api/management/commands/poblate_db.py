"""
Comando para poblar la base de datos con registros de prueba.

Ubicación:
    <tu_app>/management/commands/seed_data.py
    (recuerda crear __init__.py vacíos en management/ y management/commands/)

Uso:
    python manage.py seed_data
    python manage.py seed_data --clear                      # borra los datos previos antes de insertar
    python manage.py seed_data --user-email admin@mail.com  # usuario que registra los préstamos
"""
from datetime import time, timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from ...models import Schedule, Item, Vault, Inventory, Worker, User, Loan, LoanItems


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
            help="Email del usuario existente que se asigna a los préstamos (Loan).",
        )

    # ------------------------------------------------------------------ #
    def get_user(self, email):
        """Loan requiere un User. Se usa uno existente."""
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
            LoanItems.objects.all().delete()
            Loan.objects.all().delete()
            Inventory.objects.all().delete()
            Vault.objects.all().delete()
            Item.objects.all().delete()
            Worker.objects.all().delete()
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

        # ------------------------------ VAULT (12) ------------------------------ #
        # (piso, área asignada, ubicación física, índice de horario o None)
        vault_data = [
            (-1, "Bodega Central",           "Subterráneo, Edificio A, sala B-101",        0),
            (1,  "Informática y Tecnología", "Primer piso, Edificio A, sala 105",          1),
            (2,  "Laboratorio de Ciencias",  "Segundo piso, Edificio B, sala 210",         3),
            (1,  "Audiovisual",              "Primer piso, Edificio C, junto a auditorio", 2),
            (3,  "Administración",           "Tercer piso, Edificio A, oficina 302",       4),
            (0,  "Deportes",                 "Gimnasio, Edificio D, bodega lateral",       5),
            (2,  "Biblioteca",               "Segundo piso, Edificio C, sala 201",         None),
            (-2, "Archivo Histórico",        "Subterráneo 2, Edificio A, sala B-205",      6),
            (4,  "Laboratorio de Química",   "Cuarto piso, Edificio B, sala 410",          9),
            (1,  "Mantención",               "Primer piso, Edificio E, taller 3",          7),
            (3,  "Laboratorio de Redes",     "Tercer piso, Edificio A, sala 315",          8),
            (0,  "Eventos y Extensión",      "Planta baja, Edificio C, bodega del hall",   None),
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

        # ---------------------------- INVENTORY (20) ---------------------------- #
        # Tabla intermedia Vault <-> Item. Un ítem puede estar en varias bodegas.
        # (índice de ítem, índice de bodega)
        inventory_map = [
            (0, 1),  (0, 10), (1, 3),  (1, 11), (2, 2),  (3, 3),  (4, 0),
            (4, 9),  (5, 5),  (6, 1),  (6, 6),  (7, 3),  (8, 10), (9, 8),
            (9, 2),  (10, 9), (11, 11), (12, 11), (13, 1), (14, 5),
        ]
        inventories = Inventory.objects.bulk_create([
            Inventory(id_item=items[i], id_vault=vaults[v])
            for i, v in inventory_map
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(inventories)} registros de inventario"))

        # ----------------------------- WORKER (12) ------------------------------ #
        # RUT sin puntos ni guion (max_length=9)
        worker_data = [
            ("123456785", "María José",      "González Pérez",    "maria.gonzalez@institucion.cl",     "Ingeniería Informática"),
            ("98765432K", "Juan Pablo",      "Muñoz Soto",        "juan.munoz@institucion.cl",         "Administración"),
            ("156789012", "Camila Andrea",   "Rojas Fuentes",     "camila.rojas@institucion.cl",       "Biología"),
            ("176543218", "Felipe Ignacio",  "Díaz Contreras",    "felipe.diaz@institucion.cl",        "Comunicación Audiovisual"),
            ("189012345", "Valentina",       "Silva Morales",     "valentina.silva@institucion.cl",    "Educación Física"),
            ("143210987", "Diego Alonso",    "Torres Herrera",    "diego.torres@institucion.cl",       "Ingeniería Civil"),
            ("201234567", "Francisca",       "Reyes Castillo",    "francisca.reyes@institucion.cl",    "Psicología"),
            ("165432109", "Tomás Andrés",    "Vargas Núñez",      "tomas.vargas@institucion.cl",       "Química y Farmacia"),
            ("192837465", "Javiera Paz",     "Espinoza Araya",    "javiera.espinoza@institucion.cl",   "Ingeniería en Redes"),
            ("134567892", "Ricardo Esteban", "Fernández Lagos",   "ricardo.fernandez@institucion.cl",  "Mantención"),
            ("208765431", "Catalina Sofía",  "Pizarro Bravo",     "catalina.pizarro@institucion.cl",   "Trabajo Social"),
            ("17890123K", "Sebastián",       "Carrasco Olivares", "sebastian.carrasco@institucion.cl", "Extensión Universitaria"),
        ]
        workers = Worker.objects.bulk_create([
            Worker(rut=r, first_names=fn, last_names=ln, email=e, program=p)
            for r, fn, ln, e, p in worker_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(workers)} funcionarios"))

        # ------------------------- LOAN + LOAN ITEMS ---------------------------- #
        # Cada préstamo agrupa uno o más ítems (tabla intermedia LoanItems).
        # total_item_amount se calcula como la suma de las cantidades de sus ítems.
        # borrower guarda el ID del funcionario (Worker) que pide el préstamo.
        #
        # (índice de funcionario, días desde creación, motivo,
        #   [(índice de ítem, cantidad, días hasta devolución [negativo = ya pasó], mensaje), ...])
        loan_data = [
            (0, 10, "Clases de programación", [
                (0, 2, -3, "Devuelto en buen estado"),
                (13, 2, -3, None),
            ]),
            (1, 2, "Presentación de resultados trimestrales", [
                (1, 1, 5, None),
                (4, 1, 5, "Para conectar el proyector"),
            ]),
            (2, 7, "Práctica de microbiología", [
                (2, 4, 1, "Uso en práctica de laboratorio"),
                (9, 2, 1, None),
            ]),
            (3, 1, "Grabación de material audiovisual", [
                (3, 1, 6, "Revisar batería al devolver"),
                (11, 2, 6, None),
                (7, 1, 6, None),
            ]),
            (5, 15, None, [
                (4, 3, -14, None),
            ]),
            (6, 4, "Talleres de apoyo psicológico", [
                (6, 2, 3, None),
                (7, 1, 3, "Para dinámicas grupales"),
            ]),
            (4, 0, "Jornada deportiva", [
                (14, 1, 2, "Uso supervisado"),
                (12, 10, 2, None),
            ]),
            (8, 3, "Montaje de laboratorio de redes", [
                (8, 2, 10, "Configuración de laboratorio de redes"),
                (0, 3, 10, None),
                (4, 2, 10, None),
            ]),
            (7, 5, "Práctica de química general", [
                (9, 5, 4, None),
            ]),
            (9, 8, "Reparaciones en sala 302", [
                (10, 1, -1, "Devolución atrasada"),
                (4, 1, -1, None),
            ]),
            (11, 1, "Seminario de extensión", [
                (11, 2, 7, "Evento en auditorio"),
                (1, 1, 7, None),
                (12, 40, 7, None),
            ]),
            (10, 2, "Ceremonia de titulación", [
                (12, 30, 1, "Ceremonia de titulación"),
                (7, 2, 1, None),
                (3, 1, 1, "Registro fotográfico"),
            ]),
        ]

        loans = Loan.objects.bulk_create([
            Loan(
                loan_creation=now - timedelta(days=days),
                total_item_amount=sum(amount for _, amount, _, _ in loan_items),
                borrower=workers[w].id,
                id_user=user,
                loan_motive=motive,
            )
            for w, days, motive, loan_items in loan_data
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(loans)} préstamos"))

        loan_items = LoanItems.objects.bulk_create([
            LoanItems(
                id_loan=loan,
                id_item=items[i],
                item_amount=amount,
                loan_return=now + timedelta(days=ret),
                message=msg,
            )
            for loan, (_, _, _, li_list) in zip(loans, loan_data)
            for i, amount, ret, msg in li_list
        ])
        self.stdout.write(self.style.SUCCESS(f"  ✔ {len(loan_items)} ítems de préstamo"))

        self.stdout.write(self.style.SUCCESS("\nDatos de prueba generados correctamente."))