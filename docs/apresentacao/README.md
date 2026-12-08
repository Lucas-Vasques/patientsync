# Apresentação — PatientSync

## 1. Materiais

- [Slides (HTML)](slides.html) — baixar o arquivo pelo GitHub e abrir no navegador. Usar as setas para navegar.
- [Slides — leitura direta no GitHub](slides.md)
- [Arquitetura — diagrama da fase 1](../arquitetura/diagrama-arquitetura.pdf)
- [Modelo de dados](../modelagem/banco-de-dados/modelo-dados.png)
- [Identidade visual](../prototipos/foundation-board.png)

## 2. Aplicação

URL pública: pendente de publicação.

Ambiente local, com servidor em execução: [Login](http://127.0.0.1:8000/login/) · [Pacientes](http://127.0.0.1:8000/) · [Agenda](http://127.0.0.1:8000/agenda/) · [Relatório](http://127.0.0.1:8000/relatorio/).

## 3. Código-fonte

| Tema | Acesso direto |
|---|---|
| Arquitetura | [Configurações](../../config/settings.py) · [URLs](../../config/urls.py) |
| Dados | [Paciente](../../clinica/models.py#L3-L12) · [Agendamento e restrições](../../clinica/models.py#L14-L56) |
| Formulários | [Cadastro e validação](../../clinica/forms.py#L6-L47) |
| CRUD e busca | [Listagens](../../clinica/views.py#L11-L42) · [Cadastro e edição](../../clinica/views.py#L45-L81) · [Exclusão](../../clinica/views.py#L84-L117) |
| Interface | [Templates](../../clinica/templates/clinica) · [CSS](../../clinica/static/clinica/style.css) |
| API REST | [Contrato](../api/contrato-api.md) · [Router](../../clinica/api_urls.py#L1-L9) · [Autenticação](../../clinica/api.py#L12-L15) · [ViewSets](../../clinica/api.py#L18-L85) · [Serializers](../../clinica/serializers.py) |
| Validação da API | [Status inicial e conflito de horário](../../clinica/serializers.py#L26-L48) · [Transação](../../clinica/api.py#L71-L85) |
| Relatório | [Filtros](../../clinica/relatorio.py#L9-L20) · [Consulta e indicadores](../../clinica/relatorio.py#L22-L46) · [Template e impressão](../../clinica/templates/clinica/relatorio.html) |

## 4. Evidências

- [Resultado dos 15 testes](validacao.md)
- [Testes da API](../../clinica/test_api.py) · [Testes do relatório](../../clinica/test_relatorio.py) · [Testes das telas](../../clinica/tests.py)
