#interface interativa (menu, input, print) para o cliente admin

# --- IMPORTAÇÕES ---
# importa a função enviar_requisicao do módulo http_cliente

# --- IDENTIFICAÇÃO FIXA ---
# define o usuário fixo como "cliente3" (administrador, sem precisar perguntar ao iniciar)

# --- FUNÇÕES DAS OPERAÇÕES ADMINISTRATIVAS ---
# listar todas as tarefas: consulta GET /tasks?usuario=cliente3 e exibe todas formatadas (ID, Responsável, Título e Estado)
# alterar estado de qualquer tarefa: pede o ID da tarefa e o novo estado ("pendente" ou "concluida"), envia via PUT /tasks/<id> e exibe sucesso ([OK]) ou erro ([ERRO] 400/404)
# excluir qualquer tarefa: pede o ID da tarefa e envia DELETE /tasks/<id>?usuario=cliente3, exibindo sucesso ([OK]) ou erro ([ERRO] 404)
# verificar status do servidor: consulta GET /status para confirmar se o servidor está online

# --- MENU INTERATIVO ---
# em loop (while True)
# exibe as opções do painel administrativo (1 - Listar todas as tarefas, 2 - Alterar estado de tarefa, 3 - Excluir tarefa, 4 - Status do servidor, 5 - Sair)
# lê a escolha do administrador e chama a função correspondente
# sair encerrando o loop e fechando o programa

# --- EXECUÇÃO PRINCIPAL ---
# chama a função do menu quando o arquivo for executado diretamente (if __name__ == "__main__":)