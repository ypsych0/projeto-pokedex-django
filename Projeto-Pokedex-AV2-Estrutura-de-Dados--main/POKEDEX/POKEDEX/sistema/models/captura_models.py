from django.db import models
from django.utils import timezone

from sistema.models.treinador_models import Treinador
from sistema.models.pokemon_models import Pokemon


class Captura(models.Model):
    treinador = models.ForeignKey(Treinador, on_delete=models.CASCADE)
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    data_captura = models.DateTimeField(default=timezone.now)
    ativa = models.BooleanField(default=True)
    observacao = models.TextField(blank=True)
    status = models.CharField(
        default='T',
        max_length=1,
        choices=[
            ('T', 'Tentando'),
            ('F', 'Fugiu'),
            ('C', 'Capturado'),
            ('S', 'Solto'),
        ]
    )
