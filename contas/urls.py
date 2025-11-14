from django.urls import path
from . import views

urlpatterns=[
    path('', views.index),
    path('login/', views.logar),
    path('registrar/', views.registrar),
    path('logout/', views.sair),
]
