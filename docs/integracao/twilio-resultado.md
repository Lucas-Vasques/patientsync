# Viabilidade da Twilio WhatsApp Sandbox (Issue #6)

## O que foi testado

- Conta Trial criada e número de teste ativado; `join` enviado pelo WhatsApp.

- Credenciais lidas por variáveis de ambiente (`TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`); nada fica no código.

- Scripts em Python com a biblioteca `twilio`, com tratamento de falhas (`try/except`).

## Resultados

| Tentativa | Resultado | Significado |

|---|---|---|

| Autenticação | OK | Credenciais aceitas pela Twilio |

| Envio de texto livre (`body`) | Erro 21654 | A conta exige template (ContentSid) |

| Envio com ContentSid de exemplo | Erro 21655 | ContentSid inválido para esta conta |

| Listar templates pela API | Erro 20003 | Recurso indisponível em conta Trial |

## Conclusão

Nos testes registrados, não foi possível enviar mensagens pelo ambiente Trial: as tentativas com texto livre, ContentSid de exemplo e listagem de templates falharam. O envio automatizado não integra esta versão.

A consulta de feriados nacionais foi adotada como alternativa de integração externa. Consulte [BrasilAPI](brasilapi.md).
