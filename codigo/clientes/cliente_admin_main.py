#interface interativa (menu, input, print) para o cliente admin

# --- IMPORTAÇÕES ---
# importa a função enviar_requisicao do módulo http_cliente
from http_cliente import enviar_requisicao

# --- IDENTIFICAÇÃO FIXA ---
def main():

    # define o usuário fixo como "cliente3" (administrador, sem precisar perguntar ao iniciar)
    cliente = "cliente3"
    menu(cliente)

# --- FUNÇÕES DAS OPERAÇÕES ADMINISTRATIVAS ---
def listar_todas_tarefas(cliente):

    # listar todas as tarefas: consulta GET /tasks?usuario=cliente3 e exibe todas formatadas (ID, Responsável, Título e Estado)
    tarefas = enviar_requisicao(f"/tasks?usuario={cliente}", "GET")

    print("Tarefas cadastradas:\n")
    if tarefas[1]:
        for tarefa in tarefas[1]:
            print(f"ID: {tarefa.id} | Titulo: {tarefa.titulo} | Estado: {tarefa.estado}")

def alterar_estado():

    # alterar estado de qualquer tarefa: pede o ID da tarefa e o novo estado ("pendente" ou "concluida"), envia via PUT /tasks/<id> e exibe sucesso ([OK]) ou erro ([ERRO] 400/404)
    id = input("Digite o id correspondente a tarefa que deseja alterar: ")
    estado = None
    while estado not in ["pendente", "concluida"]:
        estado = input("Digite o novo estado da tarefa: ")

    status = enviar_requisicao(f"/tasks/<{id}>", "PUT", {"estado": estado})
    print("[ERRO]" if status[0] in ["400", "404"] else "[OK]")

def excluir_tarefa(cliente):

    # excluir qualquer tarefa: pede o ID da tarefa e envia DELETE /tasks/<id>?usuario=cliente3, exibindo sucesso ([OK]) ou erro ([ERRO] 404)
    id = input("Digite o id correspondente a tarefa que deseja excluir: ")
    status = enviar_requisicao(f"/tasks/<{id}>?usuario={cliente}", "DELETE")
    print("[ERRO]" if status[0] == "404" else "[OK]")

def verificar_status():
    
    # verificar status do servidor: consulta GET /status para confirmar se o servidor está online
    status = enviar_requisicao("/status", "GET")
    print(status[1])

# --- MENU INTERATIVO ---
def menu(cliente):

    # em loop (while True)
    while True:

        # exibe as opções do painel administrativo (1 - Listar todas as tarefas, 2 - Alterar estado de tarefa, 3 - Excluir tarefa, 4 - Status do servidor, 5 - Sair)
        print("Menu de opções:\n")
        print("1 - Listar todas as tarefas\n")
        print("2 - Alterar estado de tarefa\n")
        print("3 - Excluir tarefa\n")
        print("4 - Status de servidor\n")
        print("5 - Sair\n")
        opcao = input("Opção escolhida: ")


        # lê a escolha do administrador e chama a função correspondente
        match opcao:
            case "1":
                listar_todas_tarefas(cliente)
            case "2":
                alterar_estado()
            case "3":
                excluir_tarefa(cliente)
            case "4":
                verificar_status()
            case "5":
                break # sair encerrando o loop e fechando o programa
            case _:
                print("Digite uma entrada plausivel")
        

# --- EXECUÇÃO PRINCIPAL ---
# chama a função do menu quando o arquivo for executado diretamente (if __name__ == "__main__":)
if __name__ == "__main__":
    main()