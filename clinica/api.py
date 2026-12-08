from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from rest_framework import serializers, viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.renderers import JSONRenderer

from .models import Agendamento, Paciente
from .serializers import AgendamentoSerializer, PacienteSerializer


class ClinicaViewSet(viewsets.ModelViewSet):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    renderer_classes = [JSONRenderer]


class PacienteViewSet(ClinicaViewSet):
    queryset = Paciente.objects.order_by("nome", "pk")
    serializer_class = PacienteSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action == "list":
            nome = self.request.query_params.get("nome")
            if nome:
                queryset = queryset.filter(nome__icontains=nome)
        return queryset

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError({
                "detail": "Paciente possui agendamentos vinculados."
            })


class AgendamentoViewSet(ClinicaViewSet):
    queryset = Agendamento.objects.order_by("data", "horario", "pk")
    serializer_class = AgendamentoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action != "list":
            return queryset
        params = self.request.query_params
        if "paciente_id" in params:
            campo = serializers.IntegerField(min_value=1)
            try:
                paciente_id = campo.run_validation(params["paciente_id"])
            except serializers.ValidationError as erro:
                raise serializers.ValidationError({"paciente_id": erro.detail})
            queryset = queryset.filter(paciente_id=paciente_id)
        if "data" in params:
            try:
                data = serializers.DateField().run_validation(params["data"])
            except serializers.ValidationError as erro:
                raise serializers.ValidationError({"data": erro.detail})
            queryset = queryset.filter(data=data)
        if "status" in params:
            try:
                status = serializers.ChoiceField(
                    choices=Agendamento.STATUS
                ).run_validation(params["status"])
            except serializers.ValidationError as erro:
                raise serializers.ValidationError({"status": erro.detail})
            queryset = queryset.filter(status=status)
        return queryset

    def _salvar(self, serializer):
        try:
            with transaction.atomic():
                serializer.save()
        except IntegrityError:
            # Protege tambem contra duas gravacoes simultaneas.
            raise serializers.ValidationError({
                "detail": "Nao foi possivel salvar: verifique os dados e a disponibilidade."
            })

    def perform_create(self, serializer):
        self._salvar(serializer)

    def perform_update(self, serializer):
        self._salvar(serializer)
