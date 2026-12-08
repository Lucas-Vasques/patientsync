# Segurança

## Evidências existentes

| Ferramenta | Evidência | Resultado registrado |
|---|---|---|
| Bandit (SAST) | [Relatório inicial](bandit.txt) | 1 achado baixo (B105), confiança média; 0 médios e 0 altos |
| pip-audit (dependências) | [Relatório inicial](pip-audit.txt) | Nenhuma vulnerabilidade conhecida encontrada naquela execução |
| DAST | Pendente | Sem relatório de execução |

O Bandit registrou uma chave secreta escrita em código. É um achado pertinente: o segredo não deve ser versionado. A configuração atual usa `os.environ["SECRET_KEY"]`; a chave antiga não deve ser reutilizada. O valor foi redigido da cópia pública do relatório, mas permanece no histórico Git. Também houve um banco versionado em commit anterior; confirmar que continha exclusivamente dados fictícios e revogar credenciais que tenham sido expostas. Usar nova chave e contas de demonstração na hospedagem.

## Revalidação

Executar na versão consolidada e registrar commit, data, versões e parâmetros. Guardar as saídas reais; não editar contagens. Excluir testes que utilizam credenciais fictícias, registrando a exclusão no escopo.

```powershell
python -m pip install bandit pip-audit
python -m bandit --version
python -m pip_audit --version
python -m bandit -r clinica config -x clinica/tests.py,clinica/test_api.py,clinica/test_relatorio.py,clinica/test_feriados.py -o docs/seguranca/bandit-final.txt
python -m pip_audit -r requirements.txt -o docs/seguranca/pip-audit-final.txt
```

DAST: executar OWASP ZAP apenas contra a aplicação do grupo (não contra BrasilAPI, Twilio ou infraestrutura de terceiros). Registrar escopo autorizado, versão, data, alvo, parâmetros, resultados, severidades, falsos positivos, correções e nova verificação. Avaliar também autenticação, configuração HTTPS, cookies e acesso a dados fictícios.

A revalidação SAST, DAST e o relatório final dependem de execução e interpretação reais. Não foram realizados neste commit.
