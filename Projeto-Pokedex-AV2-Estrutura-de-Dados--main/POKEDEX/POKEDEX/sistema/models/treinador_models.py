from django.db import models
from django.utils import timezone


class Treinador(models.Model):
    nome = models.CharField(max_length=25)
    sobrenome = models.CharField(max_length=50)
    email = models.EmailField()
    cidade = models.CharField(max_length=50)
    criacao_data = models.DateTimeField(default=timezone.now)
    mensagem = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Treinadores'

    def __str__(self):
        return f'{self.nome} {self.sobrenome}'
