from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Pagina principal la cual no se encuentra totalmente definida (definir luego de realizar el sistema de cuentas)
@login_required
def home(request):
    return render(request, 'binp_front/home.html')