from django.db import models

class Produto(models.Model):
    imagem = models.ImageField(upload_to='produtos', blank=True, null=True)
    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=100)
    descricao = models.TextField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome
