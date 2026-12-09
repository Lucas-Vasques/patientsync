# DAST — análise passiva

- Ferramenta: ZAP 2.17.1.
- Relatório gerado: 09/12/2026, 02:10:23 (horário exibido pela ferramenta).
- Alvo: https://nicolas1.pythonanywhere.com.
- Escopo informado: navegação autenticada com conta de demonstração e dados fictícios, sem criação ou alteração de registros clínicos e sem ataques ativos. O relatório inclui 11 endpoints observados no alvo; os insights de outros domínios não fazem parte da análise do PatientSync.
- Duração e commit exato implantado: não registrados no relatório.
- Evidência: [relatório HTML](2026-12-09-ZAP-Report-nicolas1.pythonanywhere.com.html). Corpos HTTP e credenciais redigidos para publicação.

## Resultado

| Alto | Médio | Baixo | Informativo |
|---:|---:|---:|---:|
| 0 | 1 | 3 | 3 |

Os números representam tipos de alerta no resumo do relatório, não instâncias individuais. O relato informal de quatro baixos não corresponde ao HTML publicado; não há alerta separado de exposição da versão do servidor nesse relatório.

| Achado | Severidade / prioridade | Interpretação e ação recomendada |
|---|---|---|
| CSP ausente | Média / 1 | Limita a proteção em profundidade contra injeção de conteúdo. Definir política restritiva e adaptar o botão de impressão que usa JavaScript inline; testar todas as telas. |
| HSTS ausente | Baixa / 2 | HTTPS está em uso, mas o navegador não recebe instrução HSTS. Configurar HSTS após verificar HTTPS e proxy. |
| Cookie sem HttpOnly | Baixa / 2 | A evidência mostra o cookie CSRF; o cookie de sessão observado possui HttpOnly. Avaliar a configuração CSRF_COOKIE_HTTPONLY e testar formulários. Não equivale a comprovação de sequestro de sessão. |
| X-Content-Type-Options ausente | Baixa / 2 | O cabeçalho nosniff aparece nas respostas Django observadas, mas o alerta existe em outra resposta. Identificar o recurso afetado e corrigir a configuração de entrega, inclusive arquivos estáticos se necessário. |
| Cache-control | Informativa / 3 | Revisar políticas de cache de respostas autenticadas; algumas respostas já apresentam no-store/private. |
| Identificação de sessão | Informativa / 3 | Indicação de gerenciamento de sessão, não prova de vulnerabilidade. |
| Identificação de autenticação | Informativa / 3 | Indicação de autenticação observada, não prova de vulnerabilidade. |

## Limitações, riscos remanescentes e revalidação

A análise passiva observa as mensagens existentes, sem injetar ataques. Optou-se por não iniciar varredura ativa na aplicação publicada próxima ao prazo para preservar a disponibilidade e os dados de demonstração. Não houve correção DAST nem revalidação posterior comprovada. Os alertas acima permanecem como riscos remanescentes, com prioridade e ação proposta; a aceitação é limitada ao contexto acadêmico com dados fictícios, sujeita à confirmação do grupo. Não usar esta configuração com dados reais de pacientes.

A correção da chave secreta pertence à análise SAST e não elimina os alertas DAST. Para uma próxima verificação, aplicar as correções em ambiente de teste, conferir cabeçalhos e cookies, executar os testes funcionais e repetir a análise passiva. Uma análise ativa somente em ambiente próprio/autorizado, isolado e com escopo controlado.

Referência: https://www.zaproxy.org/docs/desktop/addons/passive-scanner/
