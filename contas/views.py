from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User

def index(request):
    return render(request, 'contas.html')

def registrar(request):
    if request.method=='POST':
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('/contas/login')
    return render(request,'registrar.html')

def logar(request):
    if request.method=='POST':
        user=authenticate(username=request.POST['username'], password=request.POST['password'])
        if user: 
            login(request,user)
            return redirect('/')
    return render(request,'login.html')

def sair(request):
    logout(request)
    return redirect('/contas/login')
