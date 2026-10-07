from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout
from django.contrib.auth.decorators import login_required
from rest_framework_simplejwt.tokens import RefreshToken
from .forms import LoginForm

def login(request):
    form = LoginForm(request, data=request.POST)
    if form.is_valid():
        user = form.get_user()

        auth_login(request, user)

        refresh = RefreshToken.for_user(user)
        request.session['access_token'] = str(refresh.access_token)
        request.session['refresh_token'] = str(refresh)

        next_url = request.GET.get('next', 'home')
        return redirect(next_url)
    else:
        form = LoginForm()
    return render(request , 'binp_front/login.html', {'form': form})

# Pagina principal la cual no se encuentra totalmente definida (definir luego de realizar el sistema de cuentas)
@login_required
def home(request):
    access_token = request.session.get('access_token','')
    return render(request, 'binp_front/home.html', {
        'access_token': access_token
    })

def logout(request):
    logout(request)
    return redirect('login')