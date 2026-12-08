# PatientSync | Central da apresentação

**Versão parcial de ensaio — 08/12/2026.** Partes 1 e 2 (Mateus e Lucas), integradas na main. Nicolas ainda será incorporado.

## Comece aqui

1. [Slides para apresentar (HTML)](slides.html): no GitHub, clique em **Download raw file** e abra o arquivo no navegador. Use as setas do teclado. Funciona offline, sem instalar nada. Também há [versão de leitura direta no GitHub](slides.md).
2. [Roteiro — falas e demonstração](roteiro.md): sequência exata para os apresentadores.
3. [Validação local](validacao.md): resultado dos 15 testes e verificações manuais informadas.

## Acessos rápidos

| Parte | O que mostrar | Abrir |
|---|---|---|
| 1 — Mateus | Arquitetura e dados | [Arquitetura](../arquitetura/diagrama-arquitetura.pdf) · [Modelo de dados](../modelagem/banco-de-dados/modelo-dados.png) |
| 1 — Mateus | Código | [Models](../../clinica/models.py) · [Forms](../../clinica/forms.py) · [Views](../../clinica/views.py) |
| 1 — Mateus | Interface | [Pacientes](../../clinica/templates/clinica/pacientes.html) · [Agenda](../../clinica/templates/clinica/agenda.html) · [CSS](../../clinica/static/clinica/style.css) |
| 2 — Lucas | API REST | [Contrato](../api/contrato-api.md) · [Rotas](../../clinica/api_urls.py) · [ViewSets](../../clinica/api.py) · [Serializers](../../clinica/serializers.py) |
| 2 — Lucas | Relatório | [View](../../clinica/relatorio.py) · [Template](../../clinica/templates/clinica/relatorio.html) |
| 2 — Lucas | Testes | [API](../../clinica/test_api.py) · [Relatório](../../clinica/test_relatorio.py) · [Telas](../../clinica/tests.py) · [Resultado](validacao.md) |

## Demonstração em outro computador

Não é necessário instalar VS Code para abrir os materiais acima. Os arquivos HTML do Django são código-fonte, não telas em execução. A demonstração ao vivo dependerá da URL pública, a inserir após a publicação pelo Nicolas. Não incluir senha ou token no GitHub.

Se a demonstração ocorrer em computador com servidor local, os endereços são:
- [Login](http://127.0.0.1:8000/login/)
- [Pacientes](http://127.0.0.1:8000/)
- [Agenda](http://127.0.0.1:8000/agenda/)
- [Relatório](http://127.0.0.1:8000/relatorio/)

Utilizar dados fictícios. Os materiais de apresentação são apoio, não substituem a demonstração exigida.
