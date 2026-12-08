from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Agendamento, Paciente


class PatientSyncAPITests(APITestCase):
    def setUp(self):
        usuario = get_user_model().objects.create_user(username="teste-api")
        token = Token.objects.create(user=usuario)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.pacientes = "/api/pacientes/"
        self.agenda = "/api/agendamentos/"
        self.paciente = Paciente.objects.create(
            nome="Paciente Ficticio", numero_contato="00000000000"
        )
        self.dados = {
            "paciente_id": self.paciente.pk,
            "data": "2026-12-09", "horario": "09:00",
            "motivo": "Teste", "status": "agendado",
        }

    def test_sem_token(self):
        self.client.credentials()
        self.assertEqual(self.client.get(self.pacientes).status_code, 401)
        self.assertEqual(self.client.get(self.agenda).status_code, 401)

    def test_crud_paciente(self):
        resposta = self.client.post(self.pacientes, {
            "nome": "Pessoa Teste", "numero_contato": "00000000001"
        }, format="json")
        self.assertEqual(resposta.status_code, 201, resposta.data)
        url = f"{self.pacientes}{resposta.data['id']}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.patch(url, {"nome": "Pessoa Editada"},
                                           format="json").status_code, 200)
        self.assertEqual(self.client.get(self.pacientes, {"nome": "Editada"}).data[0]["nome"],
                         "Pessoa Editada")
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_dados_invalidos(self):
        self.assertEqual(self.client.post(self.pacientes, {}, format="json").status_code, 400)
        self.assertEqual(self.client.post(self.agenda, {**self.dados, "paciente_id": 999999},
                                          format="json").status_code, 400)
        self.assertEqual(self.client.post(self.agenda, {**self.dados, "status": "invalido"},
                                          format="json").status_code, 400)

    def test_conflito_cancelamento_e_reutilizacao(self):
        primeira = self.client.post(self.agenda, self.dados, format="json")
        self.assertEqual(primeira.status_code, 201, primeira.data)
        self.assertEqual(self.client.post(self.agenda, self.dados,
                                          format="json").status_code, 400)
        url = f"{self.agenda}{primeira.data['id']}/"
        self.assertEqual(self.client.patch(url, {"status": "cancelado"},
                                           format="json").status_code, 200)
        segunda = self.client.post(self.agenda, self.dados, format="json")
        self.assertEqual(segunda.status_code, 201, segunda.data)
        self.assertEqual(self.client.patch(url, {"status": "agendado"},
                                           format="json").status_code, 400)
        self.assertEqual(Agendamento.objects.count(), 2)

    def test_filtros_e_exclusao_agendamento(self):
        primeira = self.client.post(self.agenda, self.dados, format="json")
        self.assertEqual(primeira.status_code, 201, primeira.data)
        segunda = self.client.post(self.agenda, {**self.dados, "data": "2026-12-10"},
                                   format="json")
        self.assertEqual(segunda.status_code, 201, segunda.data)
        resposta = self.client.get(self.agenda, {"paciente_id": self.paciente.pk,
                                                "data": "2026-12-09", "status": "agendado"})
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], primeira.data["id"])
        self.assertEqual(self.client.get(self.agenda, {"data": "invalida"}).status_code, 400)
        self.assertEqual(self.client.get(self.agenda, {"paciente_id": "abc"}).status_code, 400)
        url = f"{self.agenda}{primeira.data['id']}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_paciente_com_agendamento_protegido(self):
        self.assertEqual(self.client.post(self.agenda, self.dados, format="json").status_code, 201)
        resposta = self.client.delete(f"{self.pacientes}{self.paciente.pk}/")
        self.assertEqual(resposta.status_code, 400)
        self.assertTrue(Paciente.objects.filter(pk=self.paciente.pk).exists())

    def test_status_inicial_agendado(self):
        resposta = self.client.post(self.agenda, {
            **self.dados, "status": "cancelado",
        }, format="json")
        self.assertEqual(resposta.status_code, 400)
        self.assertEqual(Agendamento.objects.count(), 0)
        dados = {campo: valor for campo, valor in self.dados.items() if campo != "status"}
        resposta = self.client.post(self.agenda, dados, format="json")
        self.assertEqual(resposta.status_code, 201, resposta.data)
        self.assertEqual(resposta.data["status"], "agendado")
