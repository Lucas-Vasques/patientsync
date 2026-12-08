from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from clinica import views
from clinica.relatorio import relatorio

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("clinica.api_urls")),
    path("relatorio/", relatorio, name="relatorio"),
    path("login/", auth_views.LoginView.as_view(template_name="clinica/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.pacientes, name="pacientes"),
    path("pacientes/novo/", views.salvar_paciente, name="paciente_novo"),
    path("pacientes/<int:pk>/editar/", views.salvar_paciente, name="paciente_editar"),
    path("pacientes/<int:pk>/excluir/", views.excluir_paciente, name="paciente_excluir"),
    path("agenda/", views.agenda, name="agenda"),
    path("agenda/novo/", views.salvar_agendamento, name="agendamento_novo"),
    path("agenda/<int:pk>/editar/", views.salvar_agendamento, name="agendamento_editar"),
    path("agenda/<int:pk>/excluir/", views.excluir_agendamento, name="agendamento_excluir"),
]