# PatientSync

**CEUB — Ciência da Computação — Desenvolvimento Web**  
**Professor:** Felippe Pires Ferreira

O PatientSync é uma aplicação web destinada a profissionais de clínica. O projeto busca reduzir os blocos vazios de tempo causados por pacientes que esquecem de comparecer às consultas ou de cancelar seus agendamentos.

[Identidade visual](docs/prototipos/foundation-board.png)

## Estado do projeto

Fase 2 em desenvolvimento — 07/12/2026.

| Funcionalidade | Situação |
|---|---|
| Base Django, models e migrations | Na main |
| API REST de pacientes e agendamentos | Implementada e testada localmente; PR #10 |
| Relatório com filtros e impressão | Implementado e testado localmente; PR #10 |
| Telas de pacientes, agenda, busca e login | Pendentes de publicação |
| Integração WhatsApp (Twilio) | Planejada |
| Sincronização Apple Calendar (CalDAV) | Planejada |
| Configuração definitiva do banco e segurança | Pendente |
| Hospedagem HTTPS e análises SAST/DAST | Pendentes de comprovação |

A [PR #10](https://github.com/Lucas-Vasques/patientsync/pull/10) contém a implementação da API e do relatório. Ainda não foi integrada à main.

## Tecnologias

- Python e Django
- Django REST Framework (branch feat/api-rest)
- Banco relacional: PostgreSQL configurado no repositório; SQLite utilizado nos testes locais
- HTML e CSS com Django Templates
- Git e GitHub

As dependências estão em [requirements.txt](requirements.txt). Twilio e CalDAV fazem parte do planejamento de integração externa.

## Execução local

A configuração compartilhada do banco ainda não está finalizada. O PostgreSQL atualmente configurado utiliza as variáveis `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` e `DB_PORT` (padrão 5432), com SSL obrigatório.

Após configurar o banco e o ambiente local, os comandos básicos são:

```bash
python -m venv .venv
```

No Windows, use `.venv\Scripts\python.exe` no lugar de `python` nos comandos seguintes. No Linux, ative o ambiente com `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

Endereço local: http://127.0.0.1:8000/

A execução da API e do relatório foi verificada na branch `feat/api-rest`, com uma configuração local SQLite separada. A execução com o PostgreSQL compartilhado ainda não foi confirmada. As instruções definitivas serão verificadas após a integração.

Não versionar credenciais, tokens, arquivos .env ou dados reais de pacientes. A configuração da chave secreta por variável de ambiente ainda precisa ser concluída.

## API e testes

- [Contrato atualizado da API (feat/api-rest)](https://github.com/Lucas-Vasques/patientsync/blob/feat/api-rest/docs/api/contrato-api.md)
- Endpoints: `/api/pacientes/` e `/api/agendamentos/`, com autenticação por token.
- Relatório: `/relatorio/`, com autenticação por sessão.

Na branch da PR #10, foram aprovados 6 testes da API e 4 do relatório em SQLite local. As consultas HTTP autenticadas retornaram 200; sem token, 401. O relatório foi visualizado com dados fictícios.

```bash
python manage.py test clinica.test_api clinica.test_relatorio
```

O comando acima requer a branch com a implementação e um ambiente configurado. Os testes de integração e as análises de segurança ainda precisam ser concluídos.

**Aplicação publicada:** URL ainda não confirmada.

## Documentação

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
