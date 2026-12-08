from datetime import date
from unittest.mock import patch

import requests
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .feriados import _buscar_feriados, nome_do_feriado
from .models import Agendamento, Paciente


class FeriadosTests(TestCase):
    def setUp(self):
        _buscar_feriados.cache_clear()
        self.addCleanup(_buscar_feriados.cache_clear)
        usuario = get_user_model().objects.create_user(username="teste-feriados")
        self.client.force_login(usuario)
        paciente = Paciente.objects.create(nome="Pessoa Teste", numero_contato="00000000000")
        self.dados = {
            "paciente": paciente.pk, "data": "25/12/2026",
            "horario": "09:00", "motivo": "Teste",
        }

    @patch("clinica.feriados.requests.get")
    def test_alerta_feriado_no_cadastro(self, get):
        get.return_value.json.return_value = [{"date": "2026-12-25", "name": "Natal"}]
        resposta = self.client.post(reverse("agendamento_novo"), self.dados, follow=True)
        self.assertContains(resposta, "Feriado nacional: Natal")
        self.assertEqual(Agendamento.objects.count(), 1)
        get.assert_called_once_with("https://brasilapi.com.br/api/feriados/v1/2026", timeout=5)

    @patch("clinica.feriados.requests.get")
    def test_alerta_na_busca_e_cache(self, get):
        get.return_value.json.return_value = [{"date": "2026-12-25", "name": "Natal"}]
        resposta = self.client.get(reverse("agenda"), {"data": "25/12/2026"})
        self.assertContains(resposta, "Feriado nacional: Natal")
        self.assertIsNone(nome_do_feriado(date(2026, 12, 24)))
        get.assert_called_once()

    @patch("clinica.feriados.requests.get")
    def test_data_comum_sem_alerta(self, get):
        get.return_value.json.return_value = [{"date": "2026-12-25", "name": "Natal"}]
        resposta = self.client.post(reverse("agendamento_novo"), {
            **self.dados, "data": "24/12/2026",
        }, follow=True)
        self.assertNotContains(resposta, "Feriado nacional:")
        self.assertEqual(Agendamento.objects.count(), 1)

    @patch("clinica.feriados.requests.get")
    def test_indisponibilidade_nao_impede_cadastro(self, get):
        get.side_effect = requests.Timeout("timeout")
        resposta = self.client.post(reverse("agendamento_novo"), self.dados, follow=True)
        self.assertContains(resposta, "Não foi possível consultar feriados.")
        self.assertEqual(Agendamento.objects.count(), 1)

    @patch("clinica.feriados.requests.get")
    def test_limite_e_resposta_invalida(self, get):
        resposta_http = requests.Response()
        resposta_http.status_code = 429
        get.return_value.raise_for_status.side_effect = requests.HTTPError(response=resposta_http)
        resposta = self.client.get(reverse("agenda"), {"data": "25/12/2026"})
        self.assertContains(resposta, "Não foi possível consultar feriados.")
        get.return_value.raise_for_status.side_effect = None
        get.return_value.json.return_value = [{"date": "2026-12-25"}]
        resposta = self.client.get(reverse("agenda"), {"data": "25/12/2026"})
        self.assertContains(resposta, "Não foi possível consultar feriados.")
        get.return_value.json.side_effect = ValueError("JSON inválido")
        resposta = self.client.get(reverse("agenda"), {"data": "25/12/2026"})
        self.assertContains(resposta, "Não foi possível consultar feriados.")
        self.assertEqual(get.call_count, 3)
