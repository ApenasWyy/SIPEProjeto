from django import forms

class CadastroForms(forms.Form):
    nome = forms.CharField(
        label='Nome Completo', 
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite seu nome completo',
            'autocomplete': 'name',
            'autofocus': True,
        })
    )
    email = forms.CharField(
        label='E-Mail', 
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Seu@Email',
            'autocomplete': 'email',
            'autofocus': True,
        })
    )
    
    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite sua senha',
            'autocomplete': 'senha',
            'autofocus': True,
        })
    )
    
    confirmar_senha = forms.CharField(
        label='Confirmar Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite sua senha novamente',
            'autocomplete': 'confirmar_senha',
            'autofocus': True,
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')

        if senha != confirmar_senha:
            raise forms.ValidationError('As senhas não coincidem.')
        return cleaned_data