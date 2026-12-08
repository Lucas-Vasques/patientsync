# Integração externa — BrasilAPI

- Serviço: [BrasilAPI](https://brasilapi.com.br/docs), feriados nacionais.
- Requisição: GET https://brasilapi.com.br/api/feriados/v1/2026 (ano variável).
- Campos consumidos: `date` e `name`.
- Credenciais: nenhuma. Somente o ano é enviado, sem dados de pacientes.
- Código: [feriados.py](../../clinica/feriados.py) e [views.py](../../clinica/views.py).
- Fluxo: filtrar a agenda por data ou salvar uma consulta ativa; a interface apresenta um aviso quando a data coincide com um feriado. O aviso não impede o agendamento, pois a clínica pode funcionar no feriado.
- Timeout de 5 segundos; falhas HTTP (inclusive 429), conexão, JSON inválido e estrutura inesperada geram aviso de indisponibilidade. Respostas válidas ficam em cache em memória por ano (até 8 anos), reduzindo requisições.
- Demonstração: consultar 25/12/2026 na agenda e verificar o alerta de Natal; consultar outra data. O teste depende da disponibilidade do serviço.
- Testes automatizados: [test_feriados.py](../../clinica/test_feriados.py), com respostas simuladas. Cinco testes aprovados. A consulta real de 25/12/2026 (Natal), a ausência de alerta em 24/12/2026 e o cadastro em feriado foram verificados localmente. [Registro](../apresentacao/validacao.md).

A tentativa de WhatsApp está registrada em [twilio-resultado.md](twilio-resultado.md). Cancelamentos continuam manuais; os lembretes automáticos não estão implementados.
