from django.test import TestCase
from sistema.models import Treinador, Pokemon, Captura


class TreinadorTest(TestCase):
    def setUp(self):
        self.treinador = Treinador.objects.create(
            nome='Ash',
            sobrenome='Ketchum',
            email='ash@pokemon.com',
            cidade='Pallet',
        )

    def test_criar(self):
        Treinador.objects.create(
            nome='Misty',
            sobrenome='Williams',
            email='misty@pokemon.com',
            cidade='Cerulean',
        )
        self.assertEqual(Treinador.objects.count(), 2)

    def test_ler(self):
        treinador = Treinador.objects.get(pk=self.treinador.pk)
        self.assertEqual(str(treinador), 'Ash Ketchum')
        self.assertTrue(treinador.ativo)

    def test_atualizar(self):
        self.treinador.cidade = 'Viridian'
        self.treinador.save()
        self.treinador.refresh_from_db()
        self.assertEqual(self.treinador.cidade, 'Viridian')

    def test_deletar(self):
        self.treinador.delete()
        self.assertEqual(Treinador.objects.count(), 0)


class PokemonTest(TestCase):
    def setUp(self):
        self.pokemon = Pokemon.objects.create(
            nome='Pikachu',
            numero='0025',
            tipo='Elétrico',
        )

    def test_criar(self):
        Pokemon.objects.create(
            nome='Charmander',
            numero='0004',
            tipo='Fogo',
        )
        self.assertEqual(Pokemon.objects.count(), 2)

    def test_ler(self):
        pokemon = Pokemon.objects.get(pk=self.pokemon.pk)
        self.assertEqual(str(pokemon), 'Pikachu')
        self.assertEqual(pokemon.numero, '0025')

    def test_atualizar(self):
        self.pokemon.nome = 'Raichu'
        self.pokemon.numero = '0026'
        self.pokemon.save()
        self.pokemon.refresh_from_db()
        self.assertEqual(self.pokemon.nome, 'Raichu')
        self.assertEqual(self.pokemon.numero, '0026')

    def test_deletar(self):
        self.pokemon.delete()
        self.assertEqual(Pokemon.objects.count(), 0)


class CapturaTest(TestCase):
    def setUp(self):
        self.treinador = Treinador.objects.create(
            nome='Ash',
            sobrenome='Ketchum',
            email='ash@pokemon.com',
            cidade='Pallet',
        )
        self.pokemon = Pokemon.objects.create(
            nome='Pikachu',
            numero='0025',
            tipo='Elétrico',
        )
        self.captura = Captura.objects.create(
            treinador=self.treinador,
            pokemon=self.pokemon,
        )

    def test_criar(self):
        outro = Pokemon.objects.create(
            nome='Bulbasaur',
            numero='0001',
            tipo='Planta',
        )
        Captura.objects.create(
            treinador=self.treinador,
            pokemon=outro,
        )
        self.assertEqual(Captura.objects.count(), 2)

    def test_ler(self):
        captura = Captura.objects.get(pk=self.captura.pk)
        self.assertEqual(captura.treinador, self.treinador)
        self.assertEqual(captura.pokemon, self.pokemon)
        self.assertEqual(captura.status, 'T')

    def test_atualizar(self):
        self.captura.status = 'C'
        self.captura.save()
        self.captura.refresh_from_db()
        self.assertEqual(self.captura.status, 'C')

    def test_deletar(self):
        self.captura.delete()
        self.assertEqual(Captura.objects.count(), 0)
