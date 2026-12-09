# Validação — 08 e 09/12/2026

Código validado: [commit 4f2e0cf](https://github.com/Lucas-Vasques/patientsync/commit/4f2e0cff23ab1ea26d5dc2164e3ff6c05ded00d0), integrado pelo [PR #12](https://github.com/Lucas-Vasques/patientsync/pull/12).

## Testes automatizados

Resultado da execução local em SQLite:

```text
Found 20 test(s).
System check identified no issues (0 silenced).
Ran 20 tests in 1.643s

OK
```

| Grupo | Aprovados |
|---|---:|
| API REST | 7/7 |
| BrasilAPI (respostas HTTP simuladas) | 5/5 |
| Relatório | 4/4 |
| Login, CRUD e formulários | 4/4 |
| Total | 20/20 |

Os testes da integração externa cobrem feriados, data comum, cache, timeout, HTTP 429 e resposta inválida. As mensagens de indisponibilidade durante os testes são intencionais.

## Verificação manual

Verificações locais confirmadas por capturas de tela fornecidas pelo grupo:

| Operação | Resultado |
|---|---|
| Filtrar agenda em 25/12/2026 | Aviso: Feriado nacional: Natal. |
| Filtrar agenda em 24/12/2026 | Sem aviso de feriado. |
| Cadastrar consulta fictícia em 25/12/2026 às 09:00 | Registro salvo como Agendado e aviso de Natal exibido. |

A versão anterior também foi verificada quanto a login, pacientes, agenda, relatório, impressão e logout. Models e migrations estavam consistentes.

Reprodução: `python manage.py test -v 2`, após configurar o ambiente conforme o README.

Registro de execução local e verificação manual, não log de CI. Evidências de segurança posteriores: [relatórios](../seguranca/README.md).

## Verificação da hospedagem — 09/12/2026

Alvo: https://nicolas1.pythonanywhere.com. Verificações manuais realizadas pelo grupo, com capturas de tela e saída do PowerShell fornecidas durante a revisão.

| Operação | Resultado observado |
|---|---|
| Login e listagens | Acesso autenticado e registros exibidos |
| Agenda | Oito agendamentos listados |
| Filtro de 25/12/2026 | Aviso de Natal e consulta correspondente |
| Relatório sem filtros | 8 totais, 6 agendados, 2 cancelados |
| Impressão | Pré-visualização de uma página |
| GET /api/pacientes/ sem token | HTTP 401, JSON |
| GET /api/pacientes/ com token | HTTP 200, lista JSON |

A consulta autenticada foi realizada por HTTPS. Não são reproduzidos os nomes, contatos ou credenciais retornados. Confirmar que todos os registros adicionais são fictícios e trocar credenciais compartilhadas antes de disponibilizar a conta de avaliação. A identificação exata do commit implantado ainda não foi registrada. Não houve reexecução dos testes automatizados no servidor nem revalidação DAST após correções.
