from django.db import models


class Paciente(models.Model):
    nome = models.CharField(max_length=150)
    numero_contato = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Agendamento(models.Model):
    STATUS = [
        ("agendado", "Agendado"),
        ("cancelado", "Cancelado"),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT)
    data = models.DateField()
    horario = models.TimeField()
    motivo = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS,
        default="agendado",
    )

    def __str__(self):
        return f"{self.paciente.nome} — {self.data:%d/%m/%Y} às {self.horario:%H:%M}"