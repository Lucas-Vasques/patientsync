from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Agendamento, Paciente


class TelasTests(TestCase):
    def setUp(self):
        consulta = patch("clinica.views.nome_do_feriado", return_value=None)
        consulta.start()
        self.addCleanup(consulta.stop)
        self.usuario = get_user_model().objects.create_user(
            username="teste-web", password="senha-ficticia-teste"
        )
        self.paciente = Paciente.objects.create(
            nome="Paciente Teste", numero_contato="00000000000"
        )
        self.dados = {
            "paciente": self.paciente.pk, "data": "09/12/2026",
            "horario": "09:00", "motivo": "Teste",
        }

    def test_login_logout_e_protecao(self):
        self.assertRedirects(self.client.get(reverse("pacientes")),
                             "/login/?next=/")
        self.assertRedirects(self.client.post(reverse("login"), {
            "username": "teste-web", "password": "senha-ficticia-teste",
        }), reverse("pacientes"))
        self.assertEqual(self.client.get(reverse("relatorio")).status_code, 200)
        self.assertRedirects(self.client.post(reverse("logout")), reverse("login"))

    def test_crud_paciente_e_busca(self):
        self.client.force_login(self.usuario)
        self.assertRedirects(self.client.post(reverse("paciente_novo"), {
            "nome": "Pessoa Ficticia", "numero_contato": "00000000001",
        }), reverse("pacientes"))
        pessoa = Paciente.objects.get(nome="Pessoa Ficticia")
        self.assertContains(self.client.get(reverse("pacientes"), {"nome": "Ficticia"}), pessoa.nome)
        self.assertRedirects(self.client.post(reverse("paciente_editar", args=[pessoa.pk]), {
            "nome": "Pessoa Editada", "numero_contato": "00000000001",
        }), reverse("pacientes"))
        pessoa.refresh_from_db()
        self.assertEqual(pessoa.nome, "Pessoa Editada")
        self.assertRedirects(self.client.post(reverse("paciente_excluir", args=[pessoa.pk])),
                             reverse("pacientes"))
        self.assertFalse(Paciente.objects.filter(pk=pessoa.pk).exists())

    def test_agendamento_conflito_cancelamento_e_busca(self):
        self.client.force_login(self.usuario)
        self.assertRedirects(self.client.post(reverse("agendamento_novo"), self.dados),
                             reverse("agenda"))
        agendamento = Agendamento.objects.get()
        resposta = self.client.post(reverse("agendamento_novo"), self.dados)
        self.assertContains(resposta, "Já existe um agendamento ativo neste horário.")
        self.assertEqual(Agendamento.objects.count(), 1)
        self.assertContains(self.client.get(reverse("agenda"), {"nome": "Teste", "data": "09/12/2026"}), self.paciente.nome)
        self.assertRedirects(self.client.post(reverse("agendamento_editar", args=[agendamento.pk]), {
            **self.dados, "status": "cancelado",
        }), reverse("agenda"))
        self.assertRedirects(self.client.post(reverse("agendamento_novo"), self.dados),
                             reverse("agenda"))
        self.assertEqual(Agendamento.objects.count(), 2)
        self.assertRedirects(self.client.post(reverse("paciente_excluir", args=[self.paciente.pk])),
                             reverse("pacientes"))
        self.assertTrue(Paciente.objects.filter(pk=self.paciente.pk).exists())
        self.assertRedirects(self.client.post(reverse("agendamento_excluir", args=[agendamento.pk])),
                             reverse("agenda"))
        self.assertFalse(Agendamento.objects.filter(pk=agendamento.pk).exists())

    def test_novo_agendamento_status_automatico_e_formatos(self):
        self.client.force_login(self.usuario)
        url = reverse("agendamento_novo")
        resposta = self.client.get(url)
        self.assertNotIn("status", resposta.context["form"].fields)
        self.assertEqual(resposta.context["form"].fields["data"].widget.input_type, "text")
        self.assertEqual(resposta.context["form"].fields["horario"].widget.input_type, "text")
        for dados in [{"data": "31/02/2026"}, {"horario": "25:00"}]:
            resposta = self.client.post(url, {**self.dados, **dados})
            self.assertEqual(resposta.status_code, 200)
            self.assertTrue(resposta.context["form"].errors)
        self.assertEqual(Agendamento.objects.count(), 0)
        self.assertRedirects(self.client.post(url, {
            **self.dados, "status": "cancelado", "horario": "21:00",
        }), reverse("agenda"))
        agendamento = Agendamento.objects.get()
        self.assertEqual(agendamento.status, "agendado")
        self.assertEqual(agendamento.data.strftime("%d/%m/%Y"), "09/12/2026")
        self.assertEqual(agendamento.horario.strftime("%H:%M"), "21:00")
        editar = self.client.get(reverse("agendamento_editar", args=[agendamento.pk]))
        self.assertIn("status", editar.context["form"].fields)
