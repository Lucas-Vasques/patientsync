from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from .feriados import ConsultaFeriadosIndisponivel, nome_do_feriado
from .forms import AgendamentoForm, BuscaForm, FiltroAgendaForm, PacienteForm
from .models import Agendamento, Paciente

    
def _avisar_feriado(request, data):
    try:
        nome = nome_do_feriado(data)
    except ConsultaFeriadosIndisponivel:
        messages.warning(request, "Não foi possível consultar feriados. Verifique a data manualmente.")
    else:
        if nome:
            messages.warning(request, f"Feriado nacional: {nome}. Verifique o funcionamento da clínica.")


@login_required
def pacientes(request):
    filtro = BuscaForm(request.GET)
    registros = Paciente.objects.order_by("nome", "pk")

    if filtro.is_valid():
        registros = registros.filter(nome__icontains=filtro.cleaned_data["nome"])

    return render(request, "clinica/pacientes.html", {
        "registros": registros,
        "filtro": filtro,
    })


@login_required
def agenda(request):
    filtro = FiltroAgendaForm(request.GET)
    registros = Agendamento.objects.select_related("paciente").order_by(
        "data", "horario", "pk"
    )

    if filtro.is_valid():
        registros = registros.filter(
            paciente__nome__icontains=filtro.cleaned_data["nome"]
        )
        if filtro.cleaned_data["data"]:
            registros = registros.filter(data=filtro.cleaned_data["data"])
            _avisar_feriado(request, filtro.cleaned_data["data"])

    return render(request, "clinica/agenda.html", {
        "registros": registros,
        "filtro": filtro,
    })


@login_required
def salvar_paciente(request, pk=None):
    paciente = get_object_or_404(Paciente, pk=pk) if pk is not None else None
    dados = request.POST if request.method == "POST" else None
    form = PacienteForm(dados, instance=paciente)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("pacientes")

    return render(request, "clinica/formulario.html", {
        "form": form,
        "titulo": "Editar paciente" if paciente else "Novo paciente",
        "voltar": "pacientes",
    })


@login_required
def salvar_agendamento(request, pk=None):
    agendamento = get_object_or_404(Agendamento, pk=pk) if pk is not None else None
    dados = request.POST if request.method == "POST" else None
    form = AgendamentoForm(dados, instance=agendamento)

    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                form.save()
        except IntegrityError:
            form.add_error("horario", "Não foi possível salvar. Verifique a disponibilidade.")
        else:
            if form.instance.status == "agendado":
                _avisar_feriado(request, form.instance.data)
            return redirect("agenda")

    return render(request, "clinica/formulario.html", {
        "form": form,
        "titulo": "Editar agendamento" if agendamento else "Novo agendamento",
        "voltar": "agenda",
    })


@login_required
def excluir_paciente(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)

    if request.method == "POST":
        try:
            paciente.delete()
        except ProtectedError:
            messages.error(request, "O paciente possui agendamentos vinculados.")
        return redirect("pacientes")

    return render(request, "clinica/excluir.html", {
        "descricao": paciente.nome,
        "voltar": "pacientes",
    })


@login_required
def excluir_agendamento(request, pk):
    agendamento = get_object_or_404(
        Agendamento.objects.select_related("paciente"), pk=pk
    )

    if request.method == "POST":
        agendamento.delete()
        return redirect("agenda")

    return render(request, "clinica/excluir.html", {
        "descricao": (
            f"{agendamento.paciente.nome} — "
            f"{agendamento.data:%d/%m/%Y} às {agendamento.horario:%H:%M}"
        ),
        "voltar": "agenda",
    })