from django.shortcuts import render, redirect
from .forms import CadastroForms
from django.contrib.auth.models import User

def index(request):
    return render(request, 'usuarios/usuarios.html')

def login_usuario(request):
    return render(request, 'usuarios/usuarios.html')

def cadastro_usuario(request):
    form = CadastroForms()
    if request.method == 'POST':
        form = CadastroForms(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            User.objects.create_user(
                username=dados['email'],
                email=dados['email'],
                first_name=dados['nome'],
                password=dados['senha']
            )
            return redirect('login')
    else:
        form = CadastroForms()
    return render(request, 'usuarios/cadastrese.html', {'form': form})

def login(request):
    if request.method == 'POST':
        return redirect('listar_tarefas')
    return render(request, 'usuarios.html')