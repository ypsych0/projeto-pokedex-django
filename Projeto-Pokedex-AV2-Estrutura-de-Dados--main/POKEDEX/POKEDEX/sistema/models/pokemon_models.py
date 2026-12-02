from django.db import models
from django.utils import timezone


class Pokemon(models.Model):
    nome = models.CharField(max_length=25)
    numero = models.CharField(max_length=4)
    tipo = models.CharField(max_length=50)
    criacao_data = models.DateTimeField(default=timezone.now)
    mensagem = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.nome}'
