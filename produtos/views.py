from django.shortcuts import render
from .models import *
def index(request): return render(request, 'produtos.html', {'lista': Produto.objects.all()})