# interface interativa (menu, input, print) para os clientes comuns (1 e 2)

# --- IMPORTAÇÕES ---
# importa sys (para ler argumento opcional do terminal, ex.: python comum_main.py cliente1)
# importa a função enviar_requisicao do módulo http_cliente

# --- IDENTIFICAÇÃO INICIAL ---
# verifica se o usuário ("cliente1" ou "cliente2") foi passado via argumento no terminal (sys.argv)
# se não foi passado, pergunta via input() até receber um identificador válido ("cliente1" ou "cliente2")

# --- FUNÇÕES DAS OPERAÇÕES DO CLIENTE COMUM ---
# cadastrar tarefa: pede o título via input(), envia POST /tasks com {"titulo": ..., "usuario": usuario} e exibe [OK] (201) ou [ERRO]
# listar minhas tarefas: envia GET /tasks?usuario=<usuario> e exibe formatado (ID, Título e Estado) apenas as tarefas deste cliente
# concluir tarefa: pede o ID da tarefa via input(), envia PUT /tasks/<id> com {"usuario": usuario, "estado": "concluida"} e exibe [OK] (200) ou [ERRO] (403/404)
# excluir tarefa: pede o ID da tarefa via input(), envia DELETE /tasks/<id>?usuario=<usuario> e exibe [OK] (200) ou [ERRO] (403/404)

# --- MENU INTERATIVO ---
# em loop (while True)
# exibe o cabeçalho com o nome do usuário logado e as opções (1 - Cadastrar tarefa, 2 - Listar minhas tarefas, 3 - Concluir tarefa, 4 - Excluir tarefa, 5 - Sair)
# lê a escolha e chama a função correspondente
# sair encerrando o loop e fechando o programa

# --- EXECUÇÃO PRINCIPAL ---
# chama a função do menu quando o arquivo for executado diretamente (if __name__ == "__main__":)