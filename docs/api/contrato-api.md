
# Contrato da API REST — PatientSync

## Recursos

A API REST do PatientSync disponibiliza os seguintes recursos:

- Pacientes
- Agendamentos

## URL-base

Ambiente publicado: https://nicolas1.pythonanywhere.com (consulta de pacientes validada pelo grupo em 09/12/2026: HTTP 401 sem token e HTTP 200 com token).

Versão: API atual sem prefixo de versionamento. Listagens sem paginação; acesso restrito a usuários autenticados; utilizar exclusivamente dados fictícios no ambiente de avaliação. Não há limite de requisições próprio implementado.

Ambiente de desenvolvimento local:

```text
http://127.0.0.1:8000
```

## Autenticação

A API é protegida e exige autenticação por token.

O token deve ser enviado no cabeçalho da requisição:

```http
Authorization: Token <token>
```

Para gerar um token para um usuário cadastrado:

```bash
python manage.py drf_create_token nome_do_usuario
```

Requisições com credenciais ausentes ou inválidas retornam o código HTTP `401`.

---

## Pacientes

### Endpoints

| Ação | Método | Endpoint |
|---|---|---|
| Listar pacientes | GET | `/api/pacientes/` |
| Consultar um paciente | GET | `/api/pacientes/{id}/` |
| Criar paciente | POST | `/api/pacientes/` |
| Alterar paciente | PUT/PATCH | `/api/pacientes/{id}/` |
| Remover paciente | DELETE | `/api/pacientes/{id}/` |

### Parâmetros de consulta

Buscar pacientes por nome:

```text
GET /api/pacientes/?nome=João
```

### Exemplo de requisição

```http
POST /api/pacientes/
Content-Type: application/json
Authorization: Token <token>
```

```json
{
  "nome": "João Pedro",
  "numero_contato": "(61) 99999-0000"
}
```

### Exemplo de resposta

HTTP `201 Created`

```json
{
  "id": 1,
  "nome": "João Pedro",
  "numero_contato": "(61) 99999-0000"
}
```

---

## Agendamentos

### Endpoints

| Ação | Método | Endpoint |
|---|---|---|
| Listar agendamentos | GET | `/api/agendamentos/` |
| Consultar um agendamento | GET | `/api/agendamentos/{id}/` |
| Criar agendamento | POST | `/api/agendamentos/` |
| Alterar agendamento | PUT/PATCH | `/api/agendamentos/{id}/` |
| Remover agendamento | DELETE | `/api/agendamentos/{id}/` |

### Parâmetros de consulta

Buscar agendamentos por paciente:

```text
GET /api/agendamentos/?paciente_id=1
```

Filtrar agendamentos por data:

```text
GET /api/agendamentos/?data=2026-12-09
```

Filtrar agendamentos por status:

```text
GET /api/agendamentos/?status=cancelado
```

Os filtros podem ser combinados:

```text
GET /api/agendamentos/?data=2026-12-09&status=agendado
```

### Formatos dos dados

- Data: `AAAA-MM-DD`.
- Horário: `HH:MM` ou `HH:MM:SS` na requisição.
- Horário retornado: `HH:MM:SS`.
- Status permitidos: `agendado` e `cancelado`.
- Na criação (POST), o status padrão é `agendado`; enviar `cancelado` retorna HTTP 400. Alterações de status são feitas após a criação.

### Exemplo de requisição

```http
POST /api/agendamentos/
Content-Type: application/json
Authorization: Token <token>
```

```json
{
  "paciente_id": 1,
  "data": "2026-12-09",
  "horario": "16:00",
  "motivo": "Consulta demonstrativa",
  "status": "agendado"
}
```

### Exemplo de resposta

HTTP `201 Created`

```json
{
  "id": 1,
  "paciente_id": 1,
  "data": "2026-12-09",
  "horario": "16:00:00",
  "motivo": "Consulta demonstrativa",
  "status": "agendado"
}
```

### Cancelamento de agendamento

```http
PATCH /api/agendamentos/1/
Content-Type: application/json
Authorization: Token <token>
```

```json
{
  "status": "cancelado"
}
```

O cancelamento preserva o registro e permite reutilizar o horário anteriormente ocupado.

---

## Validações

A API realiza as seguintes validações:

- Validação dos campos obrigatórios.
- Verificação da existência do paciente associado.
- Validação dos formatos de data e horário.
- Validação dos valores de status.
- Bloqueio de agendamentos ativos duplicados na mesma data e horário.
- Proteção contra exclusão de pacientes com agendamentos vinculados.
- Validação dos parâmetros de consulta.

Dados inválidos retornam HTTP `400 Bad Request`.

---

## Códigos de Status HTTP

| Situação | Código |
|---|---:|
| Consulta bem-sucedida | `200` |
| Criação bem-sucedida | `201` |
| Alteração bem-sucedida | `200` |
| Remoção bem-sucedida, sem conteúdo | `204` |
| Dados ou parâmetros inválidos | `400` |
| Credenciais ausentes ou inválidas | `401` |
| Registro não encontrado | `404` |

---

## Testes da API

Os testes automatizados estão disponíveis em:

```text
clinica/test_api.py
```

Para executar os testes:

```bash
python manage.py test clinica.test_api -v 2
```

Os testes abrangem:

- Requisições sem autenticação.
- CRUD de pacientes.
- Validação de dados.
- Conflitos de horário e reutilização após cancelamento.
- Filtros e exclusão de agendamentos.
- Proteção de pacientes com agendamentos vinculados.

## Resultado da validação local

- Testes automatizados da API: 7 de 7 aprovados na execução local informada em 08/12/2026 (commit 4f2e0cf; 20 testes totais).
- Consulta de pacientes autenticada: HTTP 200.
- Consulta de agendamentos autenticada: HTTP 200.
- Requisição sem autenticação: HTTP 401.

A validação foi realizada em ambiente local com SQLite e dados fictícios.
