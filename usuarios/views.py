from django.shortcuts import render, redirect
from .forms import CadastroForms


def index(request):
    # Certifique-se de que a pasta 'templates/index/' e o 'index.html' existem
    return render(request, 'index/index.html')

def usuarios(request):
    return render(request, 'usuarios/usuarios.html')

def cadastro(request):
    form = CadastroForms()
    return render(request, 'usuarios/cadastro.html', {'form': form})