from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=200)
    idade = models.IntegerField()
    email = models.EmailField()
    contato = models.CharField(max_length=20)

    def __str__(self):
        return self.nome
