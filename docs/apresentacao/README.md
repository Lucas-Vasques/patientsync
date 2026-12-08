# Apresentação — PatientSync

## 1. Materiais

- [Slides (HTML)](slides.html) — baixar o arquivo pelo GitHub e abrir no navegador. Usar as setas para navegar.
- [Slides — leitura direta no GitHub](slides.md)
- [Arquitetura — diagrama da fase 1](../arquitetura/diagrama-arquitetura.pdf)
- [Modelo de dados — fase 1](../modelagem/banco-de-dados/modelo-dados.png)
- [Identidade visual](../prototipos/foundation-board.png)

## 2. Aplicação

URL pública informada: [PatientSync](https://nicolas1.pythonanywhere.com). Atualização da versão consolidada e verificação pública pendentes.

Ambiente local, com servidor em execução: [Login](http://127.0.0.1:8000/login/) · [Pacientes](http://127.0.0.1:8000/) · [Agenda](http://127.0.0.1:8000/agenda/) · [Relatório](http://127.0.0.1:8000/relatorio/).

## 3. Demonstração da API REST

[Contrato da API](../api/contrato-api.md) — endpoints, métodos, autenticação e exemplos JSON.

PowerShell (não requer VS Code). Usar o endereço da aplicação publicada ou, se o servidor estiver em execução no computador, o endereço local:

```powershell
$base = "http://127.0.0.1:8000"
curl.exe -i "$base/api/pacientes/"
```

Resposta esperada sem token: HTTP 401. Para consultar com autenticação, utilizar um token de conta fictícia gerado previamente no servidor. Digitar o token com a entrada oculta:

```powershell
$token = [System.Net.NetworkCredential]::new("", (Read-Host "Token de demonstracao" -AsSecureString)).Password
$headers = @{ Authorization = "Token $token" }
$r = Invoke-WebRequest -UseBasicParsing -Uri "$base/api/pacientes/" -Headers $headers
$r.StatusCode
$r.Content
$r = Invoke-WebRequest -UseBasicParsing -Uri "$base/api/agendamentos/?status=cancelado" -Headers $headers
$r.StatusCode
$r.Content
Remove-Variable token,headers,r
```

Resposta esperada: HTTP 200 e JSON com dados fictícios. Não armazenar ou projetar tokens. Esses comandos são instruções de reprodução, não resultados de uma nova execução.

## 4. Código-fonte

| Tema | Acesso direto |
|---|---|
| Arquitetura | [Configuração do banco](../../config/settings.py#L62-L67) · [URLs](../../config/urls.py) |
| Dados | [Paciente](../../clinica/models.py#L3-L12) · [Agendamento e restrições](../../clinica/models.py#L14-L56) |
| Formulários | [Cadastro e validação](../../clinica/forms.py#L6-L47) |
| CRUD e busca | [Listagens, cadastro, edição e exclusão](../../clinica/views.py) |
| Interface | [Templates](../../clinica/templates/clinica) · [CSS](../../clinica/static/clinica/style.css) |
| API REST | [Contrato](../api/contrato-api.md) · [Router](../../clinica/api_urls.py#L1-L9) · [Autenticação](../../clinica/api.py#L12-L15) · [ViewSets](../../clinica/api.py#L18-L85) · [Serializers](../../clinica/serializers.py) |
| Validação da API | [Status inicial e conflito de horário](../../clinica/serializers.py#L26-L48) · [Transação](../../clinica/api.py#L71-L85) |
| Relatório | [Filtros](../../clinica/relatorio.py#L9-L20) · [Consulta e indicadores](../../clinica/relatorio.py#L22-L46) · [Template e impressão](../../clinica/templates/clinica/relatorio.html) |

## 5. Integração externa

- [BrasilAPI](../integracao/brasilapi.md) · [Código](../../clinica/feriados.py) · [Registro da tentativa Twilio](../integracao/twilio-resultado.md).
- Na agenda, filtrar por `25/12/2026` para demonstrar o alerta; também há aviso ao salvar consulta ativa em feriado. A integração foi validada localmente; repetir na hospedagem.

## 6. Evidências

- [Resultado dos 20 testes](validacao.md)
- [Testes da API](../../clinica/test_api.py) · [Testes do relatório](../../clinica/test_relatorio.py) · [Testes das telas](../../clinica/tests.py) · [Testes da integração externa](../../clinica/test_feriados.py)
- [Segurança: SAST, dependências e DAST](../seguranca/README.md)
