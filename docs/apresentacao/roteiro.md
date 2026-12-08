# Roteiro — Mateus e Lucas

## Parte 1 — Mateus

| Fala | Mostrar |
|---|---|
| O PatientSync foi pensado para organizar pacientes e agendamentos de clínicas, reduzindo dificuldades de planejamento causadas por faltas e cancelamentos. | [Slide 1](slides.md) |
| Utilizamos Python e Django com arquitetura MVT. Model representa os dados, View processa requisições e Template apresenta a interface. Utilizamos SQLite como banco relacional. | Slide 2; [arquitetura](../arquitetura/diagrama-arquitetura.pdf) |
| Temos duas entidades: Paciente e Agendamento. Um paciente pode ter várias consultas, e cada consulta pertence a um paciente. A chave estrangeira cria esse vínculo. O ORM manipula os registros. | Slide 3; [models.py](../../clinica/models.py) |
| O profissional pode entrar no sistema, cadastrar pacientes, agendar consultas, pesquisar registros e alterar ou excluir dados. Consultas novas começam como agendadas. O sistema impede horários ativos duplicados e a exclusão de pacientes com agendamentos vinculados. | Slide 4; aplicação em funcionamento. Usar paciente fictício, criar consulta, buscar e cancelar pela edição. |

## Parte 2 — Lucas

| Fala | Mostrar |
|---|---|
| Além da interface web, implementamos uma API REST com Django REST Framework. Outros programas podem acessar pacientes e agendamentos por requisições HTTP e respostas JSON. | Slide 5; [rotas](../../clinica/api_urls.py) |
| O Router gera as rotas, o ViewSet organiza as operações CRUD e o Serializer valida os dados e representa os objetos. A API utiliza autenticação por token. Sem credencial válida, retorna 401. Com autenticação, uma consulta bem-sucedida retorna 200. | [ViewSets](../../clinica/api.py) e [Serializers](../../clinica/serializers.py); demonstração HTTP quando possível. |
| O relatório permite filtrar por período e status, calcular o total de consultas, agendados e cancelados, e imprimir ou salvar o resultado em PDF pelo navegador. | Slide 6; relatório em funcionamento; aplicar filtro e abrir impressão. |
| Verificamos a versão integrada por meio de 15 testes automatizados: sete da API, quatro do relatório e quatro das telas. Todos foram aprovados no ambiente local SQLite. | [Resultado](validacao.md) |

A partir daqui, passar a palavra ao Nicolas quando sua parte estiver pronta. Não apresentar como concluído o que ainda não foi validado.

## Demonstração da API

Em um terminal com o servidor local ativo, usar um token de demonstração armazenado em variável de ambiente, sem mostrá-lo:

```powershell
curl.exe -i http://127.0.0.1:8000/api/pacientes/
curl.exe -i -H "Authorization: Token $env:PATIENTSYNC_TOKEN" http://127.0.0.1:8000/api/pacientes/
```

Para a apresentação em outro computador, substituir localhost pelo endereço publicado e utilizar cliente HTTP autorizado. Não colocar credenciais em slides ou no repositório.
