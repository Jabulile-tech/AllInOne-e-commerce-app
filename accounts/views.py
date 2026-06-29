from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, LoginForm, RequestPasswordResetForm, PasswordResetForm
from .models import UserProfile
from .utils import generate_reset_token, build_reset_email, verify_reset_token


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        cd = form.cleaned_data
        user = User.objects.create_user(
            username=cd['username'],
            email=cd['email'],
            password=cd['password'],
        )
        UserProfile.objects.create(user=user, role=cd['role'])
        login(request, user)
        messages.success(request,
                         f"Welcome, {user.username}! Account created.")
        return redirect('home')

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        cd = form.cleaned_data
        user = authenticate(request, username=cd['username'],
                            password=cd['password'])
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('accounts:login')


def request_password_reset_view(request):
    form = RequestPasswordResetForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email']
        try:
            user = User.objects.get(email=email)
            raw_token = generate_reset_token(user)
            email_msg = build_reset_email(user, raw_token, request)
            try:
                email_msg.send()
            except Exception:
                pass  # Don't leak email delivery errors to the user
        except User.DoesNotExist:
            pass  # Prevent user enumeration

        return render(request, 'accounts/reset_email_sent.html',
                      {'email': email})

    return render(request, 'accounts/request_password_reset.html',
                  {'form': form})


def reset_password_view(request, token):
    token_obj, reason = verify_reset_token(token)

    if reason == 'expired':
        return render(request, 'accounts/password_reset_expired.html')
    if reason == 'invalid' or token_obj is None:
        return render(request, 'accounts/password_reset_invalid.html')

    form = PasswordResetForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        new_password = form.cleaned_data['password']
        user = token_obj.user
        user.set_password(new_password)
        user.save()
        token_obj.used = True
        token_obj.save()
        messages.success(request, 'Your password has been reset. Log in.')
        return redirect('accounts:login')

    return render(request, 'accounts/password_reset.html',
                  {'form': form, 'token': token})
