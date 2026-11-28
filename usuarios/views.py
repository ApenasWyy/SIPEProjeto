from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, login, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import CadastroForms

User = get_user_model()


def index(request):
    return render(request, 'usuarios/usuarios.html')


def usuarios(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        usuario = authenticate(
            request,
            username=email,
            password=senha
        )

        if usuario is not None:
            login(request, usuario)
            return redirect('painel')

        messages.error(request, 'E-mail ou senha incorretos.')

    return render(request, 'usuarios/usuarios.html')


def cadastro(request):

    if request.method == 'POST':

        form = CadastroForms(request.POST)

        if form.is_valid():

            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']

            if User.objects.filter(username=email).exists():

                form.add_error('email', 'Este e-mail já está cadastrado.')

            else:

                User.objects.create_user(
                    username=email,
                    email=email,
                    password=senha,
                    first_name=nome
                )

                messages.success(
                    request,
                    'Conta criada com sucesso! Faça login para continuar.'
                )

                return redirect('login')

    else:
        form = CadastroForms()

    return render(request, 'usuarios/cadastro.html', {'form': form})


@login_required(login_url='login')
def painel(request):
    return render(request, 'painel/painel.html')