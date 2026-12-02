from django.contrib import admin
from sistema import models


@admin.register(models.Treinador)
class TreinadorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'sobrenome', 'email', 'cidade', 'ativo',)


@admin.register(models.Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'numero', 'tipo', 'ativo',)


@admin.register(models.Captura)
class CapturaAdmin(admin.ModelAdmin):
    list_display = ('id', 'treinador', 'pokemon', 'status',)
