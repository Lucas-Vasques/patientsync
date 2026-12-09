# PatientSync

**CEUB — Ciência da Computação — Desenvolvimento Web**  
**Professor:** Felippe Pires Ferreira

O PatientSync é uma aplicação web destinada a profissionais de clínica. A versão atual centraliza cadastros, agenda, busca, cancelamento manual, API REST e relatórios para auxiliar o planejamento de consultas.

[Identidade visual](docs/prototipos/foundation-board.png)

## Estado do projeto

Fase 2 — validação local em 08/12/2026; evidências de segurança e validação funcional da hospedagem em 09/12/2026.

**[Abrir central da apresentação](docs/apresentacao/README.md)**

| Funcionalidade | Situação |
|---|---|
| Base Django, models e migrations | Integrados e validados |
| API REST de pacientes e agendamentos | Integrada; 7 testes aprovados |
| Relatório com filtros e impressão | Integrado; 4 testes aprovados |
| Telas de pacientes, agenda, busca e login | Integrados; 4 testes aprovados e validação manual informada |
| Integração externa | BrasilAPI conectada à agenda; 5 testes e consulta de feriado verificada localmente e na hospedagem |
| Banco de dados | SQLite; disco persistente informado na hospedagem |
| Segurança | Bandit reexecutado (2 baixos em testes); pip-audit sem vulnerabilidades conhecidas; DAST passivo (0 altos, 1 médio, 3 baixos, 3 informativos); riscos remanescentes documentados |
| Hospedagem HTTPS | HTTPS, login, listagens, relatório, impressão, BrasilAPI e consulta autenticada da API verificados pelo grupo |

## Tecnologias

- Python e Django
- Django REST Framework
- Banco relacional: SQLite
- HTML e CSS com Django Templates
- requests e BrasilAPI (feriados nacionais)
- Git e GitHub

Dependências: [requirements.txt](requirements.txt).

## Execução local

Utilize um banco SQLite novo. Se houver um banco da versão intermediária com a migration 0002 aplicada, preserve-o em backup e utilize outro arquivo SQLite nesta versão.

```bash
python -m venv .venv
```

Ative o ambiente virtual (Windows: `.venv\Scripts\Activate.ps1`; Linux: `source .venv/bin/activate`). Copie `.env.example` para `.env` e gere uma chave secreta local:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Preencha SECRET_KEY no arquivo .env, sem versioná-lo. Depois:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

Dados fictícios (somente em banco de demonstração novo): `python manage.py loaddata dados_demo`.

Endereço local: http://127.0.0.1:8000/ — entre com a conta de demonstração criada. Para produção, definir DEBUG=False, hosts e origens confiáveis, HTTPS, chave nova, armazenamento persistente (SQLITE_PATH se necessário) e servir os arquivos estáticos coletados.

Não versionar credenciais, tokens, arquivos .env ou bancos de dados. A configuração, as migrations e os 20 testes foram validados localmente em SQLite.

## API e testes

- [Contrato da API](docs/api/contrato-api.md)
- Endpoints: `/api/pacientes/` e `/api/agendamentos/`, com autenticação por token.
- Relatório: `/relatorio/`, com autenticação por sessão.

Na versão consolidada (commit `4f2e0cf`), foram aprovados 20 testes: 7 da API REST, 5 da BrasilAPI, 4 do relatório e 4 das telas. A consulta real de feriados e o cadastro em feriado foram verificados localmente. [Registro da validação](docs/apresentacao/validacao.md).

```bash
python manage.py test
```

**Aplicação publicada:** [PatientSync](https://nicolas1.pythonanywhere.com) — verificações funcionais realizadas pelo grupo em 09/12/2026 ([evidências](docs/apresentacao/validacao.md)). A identificação exata do commit implantado, a confirmação de que todos os registros são fictícios e a rotação de credenciais compartilhadas permanecem pendentes.

[Integração BrasilAPI](docs/integracao/brasilapi.md) · [Evidências de segurança](docs/seguranca/README.md)

## Documentação

- [Documento de visão](docs/visao/visao.md)
- [Casos de uso](docs/modelagem/casos-de-uso/especificacoes-casos-de-uso.md) · [Diagrama](docs/modelagem/casos-de-uso/diagrama-casos-de-uso.pdf)
- [Arquitetura da fase 1](docs/arquitetura/arquitetura.md) · [Diagrama](docs/arquitetura/diagrama-arquitetura.pdf)
- [Modelo de dados](docs/modelagem/banco-de-dados/modelo-dados.png)
- [Plano de integração externa da fase 1](docs/api/integracao-externa.md)
- [Protótipo da agenda](docs/prototipos/agenda.png) · [Protótipo de pacientes](docs/prototipos/pacientes.png)
- [Planejamento inicial](docs/planejamento/planejamento.md) · [Issues](https://github.com/Lucas-Vasques/patientsync/issues)

## Integrantes

- Lucas Diógenes Landim Vasques
- Mateus
- Nicolas Veiga de Vasconcelos

[Histórico de contribuições](https://github.com/Lucas-Vasques/patientsync/commits/main/)

## Uso de inteligência artificial

Foi utilizado ChatGPT para consulta, revisão, organização do repositório, geração de scripts, código da API, relatório, testes, apoio à integração externa e organização dos materiais de apresentação, além de apoio à documentação, incluindo elaboração de texto do contrato da API. A especificação acadêmica está sujeita às restrições de autoria definidas na atividade.

## Condições de uso

Projeto desenvolvido para fins acadêmicos na disciplina de Desenvolvimento Web do CEUB.
