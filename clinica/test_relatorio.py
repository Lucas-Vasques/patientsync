from datetime import date, time

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Agendamento, Paciente


class RelatorioTests(TestCase):
    def setUp(self):
        self.usuario = get_user_model().objects.create_user(username="teste-relatorio")
        self.url = reverse("relatorio")
        paciente = Paciente.objects.create(nome="Paciente Ficticio", numero_contato="00000000000")
        for dia, status in [(9, "agendado"), (10, "cancelado"), (11, "agendado")]:
            Agendamento.objects.create(paciente=paciente, data=date(2026, 12, dia), horario=time(9), status=status)

    def test_exige_login(self):
        self.assertEqual(self.client.get(self.url).status_code, 302)

    def test_totais_e_impressao(self):
        self.client.force_login(self.usuario)
        resposta = self.client.get(self.url)
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.context["totais"], {"total": 3, "agendados": 2, "cancelados": 1})
        self.assertContains(resposta, "window.print()")

    def test_filtros(self):
        self.client.force_login(self.usuario)
        resposta = self.client.get(self.url, {"inicio": "09/12/2026", "fim": "10/12/2026", "status": "cancelado"})
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.context["totais"], {"total": 1, "agendados": 0, "cancelados": 1})
        self.assertEqual(resposta.context["registros"].get().data, date(2026, 12, 10))

    def test_filtro_invalido(self):
        self.client.force_login(self.usuario)
        for filtros in [{"inicio": "11/12/2026", "fim": "09/12/2026"}, {"inicio": "abc"}, {"status": "invalido"}]:
            with self.subTest(filtros=filtros):
                resposta = self.client.get(self.url, filtros)
                self.assertEqual(resposta.status_code, 400)
                self.assertEqual(resposta.context["totais"]["total"], 0)
