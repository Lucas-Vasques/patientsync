from rest_framework import serializers

from .models import Agendamento, Paciente


class PacienteSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(source="id_paciente", read_only=True)

    class Meta:
        model = Paciente
        fields = ("id", "nome", "numero_contato")


class AgendamentoSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(source="id_agendamento", read_only=True)
    paciente_id = serializers.PrimaryKeyRelatedField(
        source="paciente", queryset=Paciente.objects.all()
    )

    class Meta:
        model = Agendamento
        fields = ("id", "paciente_id", "data", "horario", "motivo", "status")
        # A restricao condicional e validada abaixo e garantida pelo banco.
        validators = []

    def validate(self, attrs):
        atual = self.instance
        data = attrs.get("data", getattr(atual, "data", None))
        horario = attrs.get("horario", getattr(atual, "horario", None))
        status = attrs.get("status", getattr(atual, "status", "agendado"))

        if atual is None and status != "agendado":
            raise serializers.ValidationError({
                "status": "Um novo agendamento deve iniciar como agendado."
            })

        if status == "agendado" and data is not None and horario is not None:
            ocupados = Agendamento.objects.filter(
                data=data, horario=horario, status="agendado"
            )
            if atual is not None:
                ocupados = ocupados.exclude(pk=atual.pk)
            if ocupados.exists():
                raise serializers.ValidationError({
                    "horario": "Ja existe um agendamento ativo neste horario."
                })
        return attrs
