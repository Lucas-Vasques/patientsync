\# Análise SAST (Bandit) e de dependências (pip-audit)



\## Resultados

| Execução | Altos | Médios | Baixos | Observação |

|---|---|---|---|---|

| Bandit inicial (`bandit.txt`) | 0 | 0 | 1 | B105: SECRET\_KEY escrita em `config/settings.py` |

| Bandit final (`bandit-final.txt`) | 0 | 0 | 2 | B105/B106 em `clinica/tests.py` (falso positivo) |

| pip-audit inicial e final | - | - | - | Nenhuma vulnerabilidade conhecida |



\## Correção feita

O aviso inicial (SECRET\_KEY no código) foi corrigido: `settings.py` passou a ler `SECRET\_KEY` de variável de ambiente. No servidor publicado foi gerada uma chave nova, guardada apenas no arquivo `.env`, que não é versionado.



\## Avisos restantes (falsos positivos)

\- `clinica/tests.py:16` (B106) e `clinica/tests.py:30` (B105): o texto `senha-ficticia-teste` é uma senha inventada, usada apenas nos testes automáticos para criar um usuário de teste. Não é uma credencial real e não dá acesso a nenhum ambiente. Decisão: manter e documentar.

