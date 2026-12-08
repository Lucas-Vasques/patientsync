from django import forms
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import render

from .models import Agendamento


class FiltroRelatorio(forms.Form):
    inicio = forms.DateField(required=False, label="Data inicial (DD/MM/AAAA)", input_formats=["%d/%m/%Y"], widget=forms.DateInput(attrs={"placeholder": "DD/MM/AAAA", "maxlength": 10}, format="%d/%m/%Y"))
    fim = forms.DateField(required=False, label="Data final (DD/MM/AAAA)", input_formats=["%d/%m/%Y"], widget=forms.DateInput(attrs={"placeholder": "DD/MM/AAAA", "maxlength": 10}, format="%d/%m/%Y"))
    status = forms.ChoiceField(required=False, choices=[("", "Todos"), *Agendamento.STATUS])

    def clean(self):
        dados = super().clean()
        inicio, fim = dados.get("inicio"), dados.get("fim")
        if inicio and fim and inicio > fim:
            self.add_error("fim", "A data final deve ser igual ou posterior à inicial.")
        return dados


@login_required
def relatorio(request):
    form = FiltroRelatorio(request.GET)
    registros = Agendamento.objects.select_related("paciente").order_by("data", "horario", "pk")
    valido = form.is_valid()
    if valido:
        dados = form.cleaned_data
        if dados.get("inicio"):
            registros = registros.filter(data__gte=dados["inicio"])
        if dados.get("fim"):
            registros = registros.filter(data__lte=dados["fim"])
        if dados.get("status"):
            registros = registros.filter(status=dados["status"])
    else:
        registros = registros.none()

    totais = registros.aggregate(
        total=Count("pk"),
        agendados=Count("pk", filter=Q(status="agendado")),
        cancelados=Count("pk", filter=Q(status="cancelado")),
    )
    return render(request, "clinica/relatorio.html", {
        "form": form, "registros": registros, "totais": totais,
    }, status=200 if valido else 400)
