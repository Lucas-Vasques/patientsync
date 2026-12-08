# Apresentação — PatientSync

## Materiais

- [Slides (HTML)](slides.html) — baixe o arquivo e abra no navegador. Navegue com as setas.
- [Slides (leitura no GitHub)](slides.md)
- [Roteiro da demonstração](roteiro.md)
- [Validação local](validacao.md)

## Demonstração e código

| Tema | Material |
|---|---|
| Arquitetura | [Diagrama da fase 1](../arquitetura/diagrama-arquitetura.pdf) |
| Banco de dados | [Modelo de dados](../modelagem/banco-de-dados/modelo-dados.png) · [Models](../../clinica/models.py) |
| Interface | [Forms](../../clinica/forms.py) · [Views](../../clinica/views.py) · [Templates](../../clinica/templates/clinica) |
| API REST | [Contrato](../api/contrato-api.md) · [Rotas](../../clinica/api_urls.py) · [ViewSets](../../clinica/api.py) · [Serializers](../../clinica/serializers.py) |
| Relatório | [View](../../clinica/relatorio.py) · [Template](../../clinica/templates/clinica/relatorio.html) |
| Testes | [API](../../clinica/test_api.py) · [Relatório](../../clinica/test_relatorio.py) · [Telas](../../clinica/tests.py) · [Resultado](validacao.md) |

## Aplicação

URL pública: pendente de publicação.

Com o servidor local em execução: [Login](http://127.0.0.1:8000/login/) · [Pacientes](http://127.0.0.1:8000/) · [Agenda](http://127.0.0.1:8000/agenda/) · [Relatório](http://127.0.0.1:8000/relatorio/).

Utilizar dados fictícios. Os links para código-fonte não executam o sistema.
