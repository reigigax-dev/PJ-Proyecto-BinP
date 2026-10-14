from django.shortcuts import render

def login(request):
    return render(request, 'binp_front/login.html')

# Pagina principal la cual no se encuentra totalmente definida (definir luego de realizar el sistema de cuentas)
# @login_required
def home(request):
    return render(request, 'binp_front/home.html')