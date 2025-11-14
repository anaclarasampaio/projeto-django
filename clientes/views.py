from django.shortcuts import render
from .models import *
def index(request): return render(request, 'clientes.html', {'lista': Cliente.objects.all()})