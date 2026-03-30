from django.shortcuts import render, redirect
from ..forms import CustomUserCreationForm, CustomLoginForm
from django.contrib.auth import login as auth_login, logout as auth_logout


def signup(request):
    form = CustomUserCreationForm()

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    return render(request, 'registration/signup.html', {'form': form})


def login(request):
    form = CustomLoginForm(request)
    
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('inicio')

    return render(request, 'registration/login.html', {'form': form})


def logout(request):
    auth_logout(request)
    return redirect("login")
