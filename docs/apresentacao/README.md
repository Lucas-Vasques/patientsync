# Apresentação — PatientSync

## Acessos

- [Aplicação web](https://nicolas1.pythonanywhere.com)
- [Slides (HTML)](slides.html) — baixar e abrir no navegador.
- [Slides (GitHub)](slides.md)
- [Arquitetura](../arquitetura/diagrama-arquitetura.pdf) · [Modelo de dados](../modelagem/banco-de-dados/modelo-dados.png) · [Identidade visual](../prototipos/foundation-board.png)

## Código-fonte

| Tema | Arquivos |
|---|---|
| Configuração | [settings.py](../../config/settings.py) · [urls.py](../../config/urls.py) |
| Banco de dados | [models.py](../../clinica/models.py) |
| CRUD e validações | [views.py](../../clinica/views.py) · [forms.py](../../clinica/forms.py) |
| Interface | [Templates](../../clinica/templates/clinica) · [CSS](../../clinica/static/clinica/style.css) |
| API REST | [Contrato](../api/contrato-api.md) · [Router](../../clinica/api_urls.py) · [ViewSets](../../clinica/api.py) · [Serializers](../../clinica/serializers.py) |
| Relatório | [relatorio.py](../../clinica/relatorio.py) · [Template](../../clinica/templates/clinica/relatorio.html) |
| BrasilAPI | [feriados.py](../../clinica/feriados.py) · [Documentação](../integracao/brasilapi.md) · [Twilio](../integracao/twilio-resultado.md) |
| Testes | [20 testes aprovados](validacao.md) · [API](../../clinica/test_api.py) · [Relatório](../../clinica/test_relatorio.py) · [Telas](../../clinica/tests.py) · [BrasilAPI](../../clinica/test_feriados.py) |
| Segurança | [Relatórios SAST, dependências e DAST](../seguranca/README.md) |

## API REST — PowerShell

**Sem token (401 esperado)**

```powershell
$base = "https://nicolas1.pythonanywhere.com"
curl.exe -i "$base/api/pacientes/"
```

**Com token (200 esperado)**

```powershell
$token = [System.Net.NetworkCredential]::new("", (Read-Host "Token de demonstracao" -AsSecureString)).Password
$headers = @{ Authorization = "Token $token" }
$r = Invoke-WebRequest -UseBasicParsing -Uri "$base/api/pacientes/" -Headers $headers
$r.StatusCode
$r.Content
```

**Filtro de agendamentos cancelados**

```powershell
$r = Invoke-WebRequest -UseBasicParsing -Uri "$base/api/agendamentos/?status=cancelado" -Headers $headers
$r.StatusCode
$r.Content
Remove-Variable token,headers,r
```

Usar token temporário de demonstração; revogá-lo após o uso. Atualização e verificação da versão hospedada e DAST pendentes.

**BrasilAPI:** filtrar a agenda por `25/12/2026` e `24/12/2026`.
