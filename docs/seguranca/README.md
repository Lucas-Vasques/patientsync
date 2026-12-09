# Segurança — Entrega 02

## Evidências

| Ferramenta | Inicial | Revalidação |
|---|---|---|
| Bandit (SAST) | [Relatório](bandit.txt): 1 baixo (B105) | [Relatório](bandit-final.txt): 0 altos, 0 médios, 2 baixos |
| pip-audit | [Relatório](pip-audit.txt) | [Relatório](pip-audit-final.txt): nenhuma vulnerabilidade conhecida encontrada |
| ZAP 2.17.1 (DAST passivo) | [Relatório HTML](2026-12-09-ZAP-Report-nicolas1.pythonanywhere.com.html) | Sem nova varredura após correções DAST |

[Análise SAST](analise-sast.md) · [Análise DAST](analise-dast.md)

## Interpretação

Bandit: a chave secreta escrita em código foi substituída por variável de ambiente. Segundo o responsável, foi gerada uma chave nova no ambiente publicado. Os dois avisos restantes referem-se a senhas fictícias em testes automatizados; foram classificados como falsos positivos de segurança operacional. O relatório final é de 09/12/2026 (04:17 UTC); versão indicada nos links: 1.9.4. O pip-audit não identificou vulnerabilidades conhecidas na execução registrada. Versão, duração e parâmetros exatos do pip-audit e identificação exata do commit de execução não foram registrados nas saídas fornecidas.

DAST: observação de tráfego HTTP da aplicação do grupo com conta de demonstração, sem ataques ativos, conforme o registro. Resultado do relatório: 0 altos, 1 médio, 3 baixos e 3 informativos (7 tipos de alerta). As correções DAST e sua revalidação permanecem pendentes; não se afirma ausência de vulnerabilidades.

A cópia pública do ZAP mantém os cabeçalhos relevantes, métricas e classificações, com corpos HTTP e credenciais redigidos. O original continha dados de autenticação no corpo de uma requisição; a redação não elimina versões antigas do histórico. Revogar tokens compartilhados, trocar senhas expostas e invalidar sessões relacionadas antes da avaliação. A chave antiga não deve ser reutilizada. Um banco também foi versionado anteriormente; confirmar que continha exclusivamente dados fictícios. Não publicar credenciais no GitHub.

## Reprodução

Em ambiente autorizado do grupo, registrar versão, data, commit, configuração e resultados reais:

```bash
python -m bandit -r clinica config
python -m pip_audit -r requirements.txt
```

DAST: utilizar ZAP em ambiente próprio com escopo limitado ao PatientSync. A análise passiva não substitui testes ativos de segurança.
