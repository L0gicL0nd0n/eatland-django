from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginUserForm, RegisterUserForm
from menu.models import Category, Tag
from django.contrib.auth.views import PasswordChangeView, PasswordChangeDoneView
from django.urls import reverse_lazy
from .forms import UserPasswordChangeForm
from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from .forms import UserPasswordResetForm, UserSetPasswordForm
from .forms import ProfileUserForm
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):
    """Профиль пользователя"""
    if request.method == 'POST':
        form = ProfileUserForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('users:profile')
    else:
        form = ProfileUserForm(instance=request.user)
    
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    return render(request, 'users/profile.html', {
        'form': form,
        'title': 'Профиль пользователя',
        'categories': categories,
        'tags': tags,
    })

class UserPasswordReset(PasswordResetView):
    """Восстановление пароля - ввод email"""
    form_class = UserPasswordResetForm
    template_name = 'users/password_reset_form.html'
    email_template_name = 'users/password_reset_email.html'
    success_url = reverse_lazy('users:password_reset_done')
    extra_context = {'title': 'Восстановление пароля'}


class UserPasswordResetDone(PasswordResetDoneView):
    """Письмо отправлено"""
    template_name = 'users/password_reset_done.html'
    extra_context = {'title': 'Письмо отправлено'}


class UserPasswordResetConfirm(PasswordResetConfirmView):
    """Установка нового пароля"""
    form_class = UserSetPasswordForm
    template_name = 'users/password_reset_confirm.html'
    success_url = reverse_lazy('users:password_reset_complete')
    extra_context = {'title': 'Новый пароль'}


class UserPasswordResetComplete(PasswordResetCompleteView):
    """Пароль успешно изменен"""
    template_name = 'users/password_reset_complete.html'
    extra_context = {'title': 'Пароль изменен'}

class UserPasswordChange(PasswordChangeView):
    """Смена пароля"""
    form_class = UserPasswordChangeForm
    template_name = 'users/password_change_form.html'
    success_url = reverse_lazy('users:password_change_done')
    extra_context = {'title': 'Смена пароля'}


class UserPasswordChangeDone(PasswordChangeDoneView):
    """Успешная смена пароля"""
    template_name = 'users/password_change_done.html'
    extra_context = {'title': 'Пароль изменен'}

def login_user(request):
    """Авторизация пользователя"""
    if request.method == 'POST':
        form = LoginUserForm(request, data=request.POST)
        if form.is_valid():
            # Получаем username и password из формы
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Аутентификация пользователя
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                return redirect('index')
            else:
                messages.error(request, 'Неверный логин или пароль!')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = LoginUserForm()
    
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    return render(request, 'users/login.html', {
        'form': form,
        'title': 'Авторизация',
        'categories': categories,
        'tags': tags,
    })


def logout_user(request):
    """Выход пользователя"""
    logout(request)
    return redirect('index')


def register_user(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            messages.success(request, 'Регистрация прошла успешно! Теперь вы можете войти.')
            return redirect('users:login')
        else:
            # Выводим ошибки формы
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{error}')
    else:
        form = RegisterUserForm()
    
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    return render(request, 'users/register.html', {
        'form': form,
        'title': 'Регистрация',
        'categories': categories,
        'tags': tags,
    })