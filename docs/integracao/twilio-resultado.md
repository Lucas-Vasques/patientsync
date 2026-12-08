\# Viabilidade da Twilio WhatsApp Sandbox (Issue #6)



\## O que foi testado

\- Conta Trial criada e número de teste ativado; `join` enviado pelo WhatsApp.

\- Credenciais lidas por variáveis de ambiente (`TWILIO\_ACCOUNT\_SID`, `TWILIO\_AUTH\_TOKEN`); nada fica no código.

\- Scripts em Python com a biblioteca `twilio`, com tratamento de falhas (`try/except`).



\## Resultados

| Tentativa | Resultado | Significado |

|---|---|---|

| Autenticação | OK | Credenciais aceitas pela Twilio |

| Envio de texto livre (`body`) | Erro 21654 | A conta exige template (ContentSid) |

| Envio com ContentSid de exemplo | Erro 21655 | ContentSid inválido para esta conta |

| Listar templates pela API | Erro 20003 | Recurso indisponível em conta Trial |



\## Conclusão

Com a conta Trial, não foi possível enviar WhatsApp: o envio exige template, e a API/criação de templates exige upgrade pago.



\## Alternativa proposta

Lembrete de consulta por e-mail com `send\_mail` do Django (SMTP gratuito), mantendo a mesma ideia de integração externa. Aguardando aprovação do grupo.

