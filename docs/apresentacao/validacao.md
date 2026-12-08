# Validação local — 08/12/2026

Código validado: [commit 72df657](https://github.com/Lucas-Vasques/patientsync/commit/72df65776f1207ca3851fdbffb4f00f793faf858), integrado pelo [PR #11](https://github.com/Lucas-Vasques/patientsync/pull/11).

Execução local em ambiente SQLite novo:

```text
System check identified no issues (0 silenced).
Ran 15 tests in 1.495s

OK
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
```

| Grupo | Aprovados |
|---|---:|
| API REST | 7/7 |
| Relatório | 4/4 |
| Login, CRUD e formulários | 4/4 |
| Total | 15/15 |

Verificações anteriores: models e migrations consistentes; migrations aplicadas com sucesso. Verificação manual informada: login, pacientes, agenda, relatório, impressão e logout; correções de data/horário e status inicial confirmadas.

Reprodução: `python manage.py test -v 2`, após configurar o ambiente e instalar dependências conforme o README.

Registro de execução local (não é log de CI). Não comprova hospedagem, integração externa, SAST ou DAST.
