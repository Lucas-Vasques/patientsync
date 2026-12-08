# Apresentação — PatientSync

Ponto de acesso para a demonstração da Entrega 02. Os links abaixo distinguem o material disponível das funcionalidades que ainda precisam ser integradas.

**Slides:** adicionar nesta pasta o PDF `03_PatientSync_Slides_Atualizados.pdf` (versão de ensaio). Atualizar os slides com os resultados finais antes da apresentação.

## Parte 1 — Mateus: projeto, arquitetura e funcionalidades

Slides 1 a 5.

| Mostrar | Acesso |
|---|---|
| Arquitetura | [Diagrama](../arquitetura/diagrama-arquitetura.pdf) |
| Modelo de dados | [Diagrama](../modelagem/banco-de-dados/modelo-dados.png) · [models.py](../../clinica/models.py) |
| Identidade visual | [Identidade](../prototipos/foundation-board.png) |
| Telas | [Pacientes (protótipo)](../prototipos/pacientes.png) · [Agenda (protótipo)](../prototipos/agenda.png) |
| CRUD, busca e login | [Login](http://127.0.0.1:8000/login/) · [Pacientes](http://127.0.0.1:8000/) · [Agenda](http://127.0.0.1:8000/agenda/) — validar localmente |

Falar sobre o problema, Django/MVT, relacionamento entre pacientes e agendamentos, ORM e funcionamento do cadastro. Na demonstração, utilizar apenas dados fictícios.

## Parte 2 — Lucas: API REST e relatório

Slides 6 e 7. Implementação integrada nesta branch; testes integrados pendentes.

| Mostrar | Acesso |
|---|---|
| Contrato da API | [Documentação atualizada](../api/contrato-api.md) |
| Rotas | [api_urls.py](../../clinica/api_urls.py) |
| CRUD e autenticação | [api.py](../../clinica/api.py) |
| Validação e representação JSON | [serializers.py](../../clinica/serializers.py) |
| Relatório | [relatorio.py](../../clinica/relatorio.py) · [relatorio.html](../../clinica/templates/clinica/relatorio.html) |
| Testes | [API](../../clinica/test_api.py) · [Relatório](../../clinica/test_relatorio.py) |

### Demonstração local

Com o servidor iniciado na branch da implementação e o ambiente configurado:

- [Relatório](http://127.0.0.1:8000/relatorio/) — requer login. Utilizar o [login](http://127.0.0.1:8000/login/) com a conta local de demonstração.
- API: executar no PowerShell. O token válido da conta de demonstração deve estar disponível na variável de ambiente PATIENTSYNC_TOKEN, sem expor o valor na apresentação.

```powershell
curl.exe -i http://127.0.0.1:8000/api/pacientes/
curl.exe -i -H "Authorization: Token $env:PATIENTSYNC_TOKEN" http://127.0.0.1:8000/api/pacientes/
curl.exe -i -H "Authorization: Token $env:PATIENTSYNC_TOKEN" "http://127.0.0.1:8000/api/agendamentos/?status=cancelado"
```

Mostrar HTTP 401 sem token, HTTP 200 com token e a resposta JSON. No relatório, mostrar os totais, aplicar um filtro e usar a impressão do navegador.

```powershell
python manage.py test -v 2
```

Resultado já obtido em ambiente local SQLite: 10 testes aprovados (6 da API e 4 do relatório). Reexecutar após integração.

## Parte 3 — Nicolas: integração externa, publicação e segurança

Slides 8 e 9.

| Mostrar | Acesso |
|---|---|
| Integração externa | [Plano inicial](../api/integracao-externa.md) — implementação ainda não publicada |
| Aplicação hospedada | Inserir URL HTTPS após publicação |
| SAST e DAST | Inserir links dos relatórios reais após execução e revalidação |

Demonstrar a integração efetivamente implementada, a aplicação publicada e os achados de segurança com as respectivas correções. Não apresentar resultados previstos como concluídos.

## Antes da apresentação

Confirmar o banco definitivo, validar esta integração e integrar o trabalho do Nicolas, atualizar os slides e os links para a versão final, testar a demonstração e verificar as evidências. Os endereços locais acima só funcionam com o servidor em execução no computador utilizado para a apresentação.
