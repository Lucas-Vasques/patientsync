from django.db import models

class Paciente(models.Model):
    id_paciente = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=150)
    numero_contato = models.CharField(max_length=20)

    class Meta:
        db_table = "paciente"

    def __str__(self):
        return self.nome

class Agendamento(models.Model):
    STATUS = [
        ("agendado", "Agendado"),
        ("cancelado", "Cancelado"),
    ]

    id_agendamento = models.AutoField(primary_key=True)
    
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.PROTECT,
        related_name="agendamentos"
    )

    data = models.DateField()
    horario = models.TimeField()
    motivo = models.TextField(blank=True, null=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS,
        default="agendado"
    )

    class Meta:
        db_table = "agendamento"

        constraints = [
            models.UniqueConstraint(
                fields=["data", "horario"],
                condition=models.Q(status="agendado"),
                name="horario_agendado_unico"
            ),
            models.CheckConstraint(
                condition=models.Q(
                    status__in=["agendado", "cancelado"]
                ),
                name="ck_status"
            )
        ]

    def __str__(self):
        return f"{self.paciente} - {self.data} {self.horario}"