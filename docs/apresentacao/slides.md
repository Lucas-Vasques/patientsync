# PatientSync
**CEUB · Desenvolvimento Web · Prof. Felippe Pires Ferreira**

## 1 — Problema e proposta

Organizar pacientes e agendamentos em uma clínica.

- Problema: consultas esquecidas ou canceladas deixam horários ociosos.
- Público-alvo: profissionais de clínica e assistentes.
- Versão atual: cadastro, agenda, cancelamento manual, busca, API e relatório.

## 2 — Arquitetura

**Navegador → URLs → Views → Models/ORM → SQLite**

- Python e Django (MVT).
- HTML e CSS: interface.
- Django REST Framework: acesso por API.
- Um banco relacional compartilhado pelas funcionalidades.

[Diagrama original](../arquitetura/diagrama-arquitetura.pdf) — a versão atual usa SQLite; o diagrama da fase 1 registra o planejamento inicial.

## 3 — Modelo de dados

| Paciente | Agendamento |
|---|---|
| id_paciente (PK) | id_agendamento (PK) |
| nome | paciente_id (FK) |
| numero_contato | data, horário, motivo, status |

**1 paciente → 0..* agendamentos**

Horários ativos únicos; cancelamento libera horário; paciente com agendamentos vinculados não pode ser excluído.

## 4 — Demonstração da interface

Login → cadastrar paciente → criar consulta → pesquisar → editar/cancelar.

- Data: DD/MM/AAAA; horário: HH:MM.
- Status inicial automático: Agendado.
- Exclusão protegida quando há agendamentos vinculados.

## 5 — API REST

**Cliente HTTP → Router → ViewSet → Serializer/ORM → JSON**

| Recurso | Endpoint |
|---|---|
| Pacientes | /api/pacientes/ |
| Agendamentos | /api/agendamentos/ |

GET, POST, PUT, PATCH e DELETE. Token obrigatório. HTTP 401 sem token; 200 em consulta autorizada; 400 para dados inválidos.

[Contrato da API](../api/contrato-api.md)

## 6 — Relatório e testes

Filtros por período e status. Indicadores: total, agendados e cancelados. Impressão ou salvamento em PDF pelo navegador.

**20 testes aprovados localmente:** 7 API REST · 5 BrasilAPI · 4 relatório · 4 telas.

[Registro da validação](validacao.md)

---

## 7 — Integração externa

**BrasilAPI — feriados nacionais.** A agenda consulta o ano, recebe datas e nomes e apresenta um aviso ao profissional. Timeout de 5 segundos, cache por ano e tratamento de falhas. O cadastro não é bloqueado por indisponibilidade.

[Integração externa](../integracao/brasilapi.md) — consulta e cadastro em feriado validados localmente.

## 8 — Publicação

- [PythonAnywhere — endereço informado](https://nicolas1.pythonanywhere.com).
- HTTPS, DEBUG desativado e SQLite em armazenamento persistente, conforme informado pelo responsável.
- Variáveis de ambiente para segredos e configurações.
- Atualização e verificação da versão consolidada na hospedagem: pendentes.

## 9 — Segurança

- Bandit inicial: 1 achado baixo (chave no código); configuração atual por variável de ambiente.
- pip-audit inicial: nenhuma vulnerabilidade conhecida encontrada naquela execução.
- Revalidação SAST e DAST: pendentes.

[Evidências](../seguranca/README.md)

## 10 — Decisões e conclusão

- SQLite simplificou a configuração e a validação local.
- Django e DRF permitem compartilhar a lógica e os dados entre interface e API.
- BrasilAPI substituiu a tentativa não concluída de integração com WhatsApp; cancelamento permanece manual.
- Validações e testes protegem os fluxos críticos; não substituem análises de segurança.
- Aprendizados: integração de componentes, versionamento, tratamento de falhas e verificação.
