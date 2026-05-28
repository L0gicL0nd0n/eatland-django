from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm


class ProfileUserForm(forms.ModelForm):
    """Форма для редактирования профиля"""
    username = forms.CharField(
        label='Логин',
        disabled=True,
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    email = forms.EmailField(
        label='E-mail',
        disabled=True,
        widget=forms.EmailInput(attrs={'class': 'form-input'})
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input'}),
        }

class UserPasswordResetForm(PasswordResetForm):
    """Форма для восстановления пароля (ввод email)"""
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(attrs={'class': 'form-input'})
    )


class UserSetPasswordForm(SetPasswordForm):
    """Форма для установки нового пароля"""
    new_password1 = forms.CharField(
        label='Новый пароль',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    new_password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )

class UserPasswordChangeForm(PasswordChangeForm):
    """Форма для смены пароля"""
    old_password = forms.CharField(
        label='Старый пароль',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    new_password1 = forms.CharField(
        label='Новый пароль',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    new_password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )

class LoginUserForm(AuthenticationForm):
    """Форма для авторизации пользователя"""
    username = forms.CharField(
        label='Логин', 
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Введите логин'})
    )
    password = forms.CharField(
        label='Пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Введите пароль'})
    )
    
    error_messages = {
        'invalid_login': 'Неверный логин или пароль. Пожалуйста, попробуйте снова.',
        'inactive': 'Этот аккаунт неактивен.',
    }


class RegisterUserForm(UserCreationForm):
    """Форма для регистрации пользователя"""
    username = forms.CharField(
        label='Логин', 
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Введите логин'})
    )
    email = forms.EmailField(
        label='E-mail', 
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'example@mail.com'})
    )
    password1 = forms.CharField(
        label='Пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Введите пароль'})
    )
    password2 = forms.CharField(
        label='Повтор пароля', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Повторите пароль'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ваше имя'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ваша фамилия'}),
        }

    def clean_email(self):
        """Проверка уникальности email"""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('Пользователь с таким E-mail уже существует!')
        return email

    def clean_username(self):
        """Проверка уникальности username"""
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError('Пользователь с таким логином уже существует!')
        return username