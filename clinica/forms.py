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
        labels = {"data": "Data (DD/MM/AAAA)", "horario": "Horário (HH:MM)"}
        widgets = {
            "data": forms.DateInput(
                format="%d/%m/%Y", attrs={"placeholder": "DD/MM/AAAA", "maxlength": 10}
            ),
            "horario": forms.TimeInput(
                format="%H:%M", attrs={"placeholder": "HH:MM", "maxlength": 5}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            self.fields.pop("status")
            self.instance.status = "agendado"
        self.fields["paciente"].queryset = Paciente.objects.order_by("nome")
        self.fields["data"].input_formats = ["%d/%m/%Y"]
        self.fields["horario"].input_formats = ["%H:%M"]

    def clean(self):
        dados = super().clean()
        data, horario = dados.get("data"), dados.get("horario")
        if dados.get("status", self.instance.status) == "agendado" and data and horario:
            ocupados = Agendamento.objects.filter(
                data=data, horario=horario, status="agendado"
            )
            if self.instance.pk:
                ocupados = ocupados.exclude(pk=self.instance.pk)
            if ocupados.exists():
                self.add_error("horario", "Já existe um agendamento ativo neste horário.")
        return dados


class BuscaForm(forms.Form):
    nome = forms.CharField(required=False, label="Nome do paciente")


class FiltroAgendaForm(BuscaForm):
    data = forms.DateField(
        required=False,
        label="Data (DD/MM/AAAA)",
        input_formats=["%d/%m/%Y"],
        widget=forms.DateInput(
            format="%d/%m/%Y", attrs={"placeholder": "DD/MM/AAAA", "maxlength": 10}
        ),
    )