# IA:
## Prompt principal

Atue como um desenvolvedor Python sênior especialista em Flet e SQLite. Preciso desenvolver um sistema de cadastro de clientes com as seguintes especificações:

1. Interface (Flet):
Crie uma tela de cadastro com os campos: Nome, CPF, E-mail, Telefone, CEP, Logradouro, Bairro, Cidade, UF, Número e Complemento.
Adicione botões para: 'Buscar CEP', 'Salvar', 'Limpar' e 'Excluir Selecionado'.
Inclua um DataTable abaixo do formulário para listar: ID, Nome, CPF, CEP e Cidade/UF. Ao clicar em uma linha, os dados devem carregar nos campos para edição e o botão 'Atualizar' deve aparecer.

2. Funcionalidades e Regras:
Consumo de API: Ao clicar em 'Buscar CEP', consulte a API https://viacep.com.br/ws/{cep}/json/. Preencha automaticamente Logradouro, Bairro, Cidade e UF. Trate erros de CEP inválido, resposta nula ou falta de internet.
Validação: Valide se Nome, CPF, E-mail e CEP foram preenchidos. Use Regex para validar o formato do CPF e do E-mail.
Persistência: Utilize SQLite para criar uma tabela clientes e implemente o CRUD completo (Create, Read, Update, Delete).

3. Requisitos de Saída:
Organize o código de forma limpa, utilizando funções separadas para o banco de dados e para a interface.
Adicione o comentário # IA: em todos os trechos de código que você gerar.
Forneça uma explicação breve da estrutura de pastas sugerida.
