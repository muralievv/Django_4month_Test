from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect
from .form import RegisterForm
from .form import LoginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def register_view(request):
    if request.method == 'GET':
        forms = RegisterForm()
        return render(request, 'users/register.html', context={'form': forms})
    elif request.method == 'POST':
            forms = RegisterForm(request.POST)
            if forms.is_valid():
                forms.cleaned_data.__delitem__('confirm_password')
                User.objects.create_user(**forms.cleaned_data)
                return HttpResponse("User registered successfully.")
            else:
                return HttpResponse("Invalid data submitted.")

def login_view(request):
    if request.method == 'GET':
        forms = LoginForm()
        return render(request, 'users/login.html', context={'form': forms})
    elif request.method == 'POST':
            forms = LoginForm(request.POST)
            if forms.is_valid():
                user = authenticate(**forms.cleaned_data)
                if user is not None:
                    login(request, user)
                    return redirect('home')
                else:
                    return render(request, "users/login.html", {
                    "form": forms, 
                    "error": "Неверный логин или пароль"
                })
            else:
                forms = LoginForm()
                return render(request, "users/login.html", context={"form": forms})
@login_required(login_url="/login/")
def logout_view(request):
    if request.method == "GET":
     logout(request)
     return redirect('home')

def profile_view(request):
    if request.method == "GET":
        user = request.user
        products = user.product.all()
        return render(request, 'users/profile.html', context={'user': user, 'product': product})


