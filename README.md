# PatientSync

**CEUB — Ciência da Computação — Desenvolvimento Web**  
**Professor:** Felippe Pires Ferreira

O PatientSync é uma aplicação web destinada a profissionais de clínica. A versão atual centraliza cadastros, agenda, busca, cancelamento manual, API REST e relatórios para auxiliar o planejamento de consultas.

[Identidade visual](docs/prototipos/foundation-board.png)

## Estado do projeto

Fase 2 — integração externa incorporada; validação final pendente.

**[Abrir central da apresentação](docs/apresentacao/README.md)**

| Funcionalidade | Situação |
|---|---|
| Base Django, models e migrations | Integrados e validados |
| API REST de pacientes e agendamentos | Integrada; 7 testes aprovados |
| Relatório com filtros e impressão | Integrado; 4 testes aprovados |
| Telas de pacientes, agenda, busca e login | Integrados; 4 testes aprovados e validação manual informada |
| Integração externa | BrasilAPI conectada à agenda; testes e demonstração ao vivo pendentes |
| Banco de dados | SQLite nesta versão; armazenamento persistente na hospedagem a confirmar |
| Segurança | Bandit e pip-audit iniciais registrados; revalidação e DAST pendentes |
| Hospedagem HTTPS | URL pública pendente |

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

Endereço local: http://127.0.0.1:8000/ — entre com a conta de demonstração criada. Para produção, definir DEBUG=False, hosts e origens confiáveis, HTTPS, chave nova, armazenamento persistente (SQLITE_PATH se necessário) e servir os arquivos estáticos coletados.

Não versionar credenciais, tokens, arquivos .env ou bancos de dados. A configuração, as migrations e os 15 testes anteriores foram validados localmente em SQLite; reexecutar após a integração externa.

## API e testes

- [Contrato da API](docs/api/contrato-api.md)
- Endpoints: `/api/pacientes/` e `/api/agendamentos/`, com autenticação por token.
- Relatório: `/relatorio/`, com autenticação por sessão.

Na versão integrada (commit `72df657`), foram executados 15 testes com sucesso: 7 da API, 4 do relatório e 4 das telas. A interface foi verificada manualmente com dados fictícios. [Registro da validação](docs/apresentacao/validacao.md).

```bash
python manage.py test
```

Foram adicionados cinco testes da integração externa, ainda sem execução confirmada.

**Aplicação publicada:** URL ainda não confirmada.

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

Foi utilizado ChatGPT para consulta, revisão, organização do repositório, geração de scripts, código da API, relatório, testes, apoio à integração externa, testes e organização dos materiais de apresentação, além de apoio à documentação, incluindo elaboração de texto do contrato da API. A especificação acadêmica está sujeita às restrições de autoria definidas na atividade.

## Condições de uso

Projeto desenvolvido para fins acadêmicos na disciplina de Desenvolvimento Web do CEUB.
