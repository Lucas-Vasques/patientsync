# Apresentação — PatientSync

## Materiais

- [Slides](slides.html) — baixar o HTML e abrir no navegador; avançar com as setas.
- [Slides — leitura no GitHub](slides.md)
- [Diagrama de arquitetura — fase 1](../arquitetura/diagrama-arquitetura.pdf)
- [Modelo de dados](../modelagem/banco-de-dados/modelo-dados.png)
- [Identidade visual](../prototipos/foundation-board.png)

## Aplicação

URL pública: pendente de publicação.

Ambiente local (servidor em execução): [Login](http://127.0.0.1:8000/login/) · [Pacientes](http://127.0.0.1:8000/) · [Agenda](http://127.0.0.1:8000/agenda/) · [Relatório](http://127.0.0.1:8000/relatorio/).

## Código e evidências

| Tema | Material |
|---|---|
| Dados | [Models](../../clinica/models.py) |
| Interface | [Forms](../../clinica/forms.py) · [Views](../../clinica/views.py) · [Templates](../../clinica/templates/clinica) |
| API REST | [Contrato](../api/contrato-api.md) · [Rotas](../../clinica/api_urls.py) · [ViewSets](../../clinica/api.py) · [Serializers](../../clinica/serializers.py) |
| Relatório | [View](../../clinica/relatorio.py) · [Template](../../clinica/templates/clinica/relatorio.html) |
| Testes | [Resultado](validacao.md) · [API](../../clinica/test_api.py) · [Relatório](../../clinica/test_relatorio.py) · [Telas](../../clinica/tests.py) |
