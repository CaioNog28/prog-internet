import json

from django.test import TestCase
from django.urls import reverse

from .models import Jogo


class ApiJogosTests(TestCase):
    def setUp(self):
        self.jogo = Jogo.objects.create(
            titulo="Hades",
            plataforma="PC",
            genero="Ação",
            ano_lancamento=2020,
            concluido=False,
        )

    def test_listar_jogos(self):
        resposta = self.client.get(reverse("api_jogos"))
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.json()["jogos"]), 1)

    def test_cadastrar_jogo(self):
        dados = {
            "titulo": "Stardew Valley",
            "plataforma": "PC",
            "genero": "Simulação",
            "ano_lancamento": 2016,
        }
        resposta = self.client.post(
            reverse("api_jogos"),
            data=json.dumps(dados),
            content_type="application/json",
        )
        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(Jogo.objects.count(), 2)

    def test_recusar_cadastro_incompleto(self):
        resposta = self.client.post(
            reverse("api_jogos"),
            data=json.dumps({"titulo": "Jogo sem dados"}),
            content_type="application/json",
        )
        self.assertEqual(resposta.status_code, 400)
        self.assertIn("erro", resposta.json())

    def test_buscar_jogo_inexistente(self):
        resposta = self.client.get(reverse("api_jogo_detalhe", args=[999]))
        self.assertEqual(resposta.status_code, 404)
        self.assertIn("erro", resposta.json())

    def test_alterar_jogo(self):
        resposta = self.client.put(
            reverse("api_jogo_detalhe", args=[self.jogo.id]),
            data=json.dumps({"concluido": True}),
            content_type="application/json",
        )
        self.assertEqual(resposta.status_code, 200)
        self.jogo.refresh_from_db()
        self.assertTrue(self.jogo.concluido)

    def test_excluir_jogo(self):
        resposta = self.client.delete(reverse("api_jogo_detalhe", args=[self.jogo.id]))
        self.assertEqual(resposta.status_code, 204)
        self.assertFalse(Jogo.objects.filter(pk=self.jogo.id).exists())
