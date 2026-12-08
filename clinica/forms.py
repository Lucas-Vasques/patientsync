from django import forms

from .models import Agendamento, Paciente


class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = ("nome", "numero_contato")
        labels = {"numero_contato": "Número de contato"}


class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ("paciente", "data", "horario", "motivo", "status")
        labels = {"horario": "Horário"}
        widgets = {
            "data": forms.DateInput(
                format="%Y-%m-%d", attrs={"type": "date"}
            ),
            "horario": forms.TimeInput(
                format="%H:%M", attrs={"type": "time"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["paciente"].queryset = Paciente.objects.order_by("nome")
        self.fields["data"].input_formats = ["%Y-%m-%d"]
        self.fields["horario"].input_formats = ["%H:%M"]


class BuscaForm(forms.Form):
    nome = forms.CharField(required=False, label="Nome do paciente")


class FiltroAgendaForm(BuscaForm):
    data = forms.DateField(
        required=False,
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(
            format="%Y-%m-%d", attrs={"type": "date"}
        ),
    )