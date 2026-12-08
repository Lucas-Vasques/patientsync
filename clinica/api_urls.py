from rest_framework.routers import DefaultRouter

from .api import AgendamentoViewSet, PacienteViewSet

router = DefaultRouter()
router.register("pacientes", PacienteViewSet, basename="paciente")
router.register("agendamentos", AgendamentoViewSet, basename="agendamento")

urlpatterns = router.urls
