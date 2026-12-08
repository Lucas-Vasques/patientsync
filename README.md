# PatientSync

**CEUB — Ciência da Computação — Desenvolvimento Web**  
**Professor:** Felippe Pires Ferreira

O PatientSync é uma aplicação web destinada a profissionais de clínica. O projeto busca reduzir os blocos vazios de tempo causados por pacientes que esquecem de comparecer às consultas ou de cancelar seus agendamentos.

[Identidade visual](docs/prototipos/foundation-board.png)

## Estado do projeto

Fase 2 em integração — 08/12/2026.

| Funcionalidade | Situação |
|---|---|
| Base Django, models e migrations | Integrados nesta branch |
| API REST de pacientes e agendamentos | Implementada; testes da versão anterior aprovados |
| Relatório com filtros e impressão | Implementado; testes da versão anterior aprovados |
| Telas de pacientes, agenda, busca e login | Implementados; validação integrada pendente |
| Integração WhatsApp (Twilio) | Planejada |
| Sincronização Apple Calendar (CalDAV) | Planejada |
| Banco de dados | SQLite nesta versão; armazenamento persistente na hospedagem a confirmar |
| Hospedagem HTTPS e análises SAST/DAST | Pendentes de comprovação |

Esta branch integra o CRUD e login do Mateus com a API e relatório do [PR #10](https://github.com/Lucas-Vasques/patientsync/pull/10). Integração externa, publicação e análises de segurança ainda pendentes.

## Tecnologias

- Python e Django
- Django REST Framework
- Banco relacional: SQLite
- HTML e CSS com Django Templates
- Git e GitHub

As dependências estão em [requirements.txt](requirements.txt). Twilio e CalDAV fazem parte do planejamento de integração externa.

## Execução local

Use um banco SQLite novo de demonstração. Se já utilizou a migration 0002 da versão intermediária do Mateus, faça backup do banco antigo antes de trocar de branch; não aplique esta versão sobre ele. Nesta integração foi mantido o modelo e a migration 0001 originais para preservar a regra de horários únicos.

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

Não versionar credenciais, tokens, arquivos .env ou bancos de dados. Os comandos desta versão precisam ser validados em ambiente com Django instalado.

## API e testes

- [Contrato da API](docs/api/contrato-api.md)
- Endpoints: `/api/pacientes/` e `/api/agendamentos/`, com autenticação por token.
- Relatório: `/relatorio/`, com autenticação por sessão.

Na branch da PR #10, foram aprovados 6 testes da API e 4 do relatório em SQLite local. As consultas HTTP autenticadas retornaram 200; sem token, 401. O relatório foi visualizado com dados fictícios.

```bash
python manage.py test
```

Foram adicionados testes de login e CRUD das telas; a execução dos testes integrados e as análises de segurança ainda precisam ser concluídas.

**Aplicação publicada:** URL ainda não confirmada.

## Documentação

- [Central da apresentação](docs/apresentacao/README.md)

- [Documento de visão](docs/visao/visao.md)
- [Casos de uso](docs/modelagem/casos-de-uso/especificacoes-casos-de-uso.md) · [Diagrama](docs/modelagem/casos-de-uso/diagrama-casos-de-uso.pdf)
- [Arquitetura](docs/arquitetura/arquitetura.md) · [Diagrama](docs/arquitetura/diagrama-arquitetura.pdf)
- [Modelo de dados](docs/modelagem/banco-de-dados/modelo-dados.png)
- [Plano de integração externa](docs/api/integracao-externa.md)
- [Protótipo da agenda](docs/prototipos/agenda.png) · [Protótipo de pacientes](docs/prototipos/pacientes.png)
- [Planejamento inicial](docs/planejamento/planejamento.md) · [Issues](https://github.com/Lucas-Vasques/patientsync/issues)

Os documentos e arquivos editáveis da primeira fase permanecem em `docs/`. As alterações de escopo e arquitetura deverão ser registradas pelo grupo após a integração.

## Integrantes

| Integrante | Responsabilidade atual |
|---|---|
| Lucas Diógenes Landim Vasques | API REST e relatório |
| Mateus | Base Django, banco, CRUD e telas |
| Nicolas Veiga de Vasconcelos | Integração externa, testes, segurança e hospedagem |

As responsabilidades de Mateus e Nicolas correspondem à divisão de trabalho proposta pelo grupo; as issues ainda precisam ser atribuídas formalmente.

## Uso de inteligência artificial

Foi utilizado ChatGPT para consulta, revisão, organização do repositório, geração de scripts, código da API, relatório, testes e apoio à documentação, incluindo elaboração de texto do contrato da API. O uso deve ser informado ao professor de forma fiel. A especificação acadêmica está sujeita às restrições de autoria definidas na atividade.

## Licença

Projeto desenvolvido para fins acadêmicos na disciplina de Desenvolvimento Web do CEUB.
