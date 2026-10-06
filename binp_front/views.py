from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Pagina de Login la cual requierira la utilizacion de un sistema de cuentas (aun pendiente)
@login_required
def login(request):
    return render(request)

# Pagina principal la cual no se encuentra totalmente definida (definir luego de realizar el sistema de cuentas)
def home(request):
    return render(request)