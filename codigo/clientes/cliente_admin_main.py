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
    status, tarefas = enviar_requisicao(f"/tasks?usuario={cliente}", "GET")

    # verifica se a consulta retornou sucesso (200) e percorre a lista de dicionários
    if status == 200:
        print("Tarefas cadastradas:\n")
        if not tarefas:
            print("Nenhuma tarefa encontrada.")
        for tarefa in tarefas:
            print(f"ID: {tarefa['id']} | Responsável: {tarefa['responsavel']} | Título: {tarefa['titulo']} | Estado: {tarefa['estado']}")
    elif status is not None:
        print(f"[ERRO {status}] {tarefas.get('erro', 'Erro ao listar tarefas.')}")

def alterar_estado(cliente):

    # alterar estado de qualquer tarefa: pede o ID da tarefa e o novo estado ("pendente" ou "concluida"), envia via PUT /tasks/<id> e exibe sucesso ([OK]) ou erro ([ERRO] 400/404)
    id_tarefa = input("Digite o id correspondente a tarefa que deseja alterar: ").strip()
    estado = None
    while estado not in ["pendente", "concluida"]:
        estado = input("Digite o novo estado da tarefa (pendente/concluida): ").strip()

    # envia também o campo "usuario" no corpo JSON para que o servidor valide a permissão administrativa
    status, resp = enviar_requisicao(f"/tasks/{id_tarefa}", "PUT", {"usuario": cliente, "estado": estado})
    if status == 200:
        print("[OK] Estado atualizado com sucesso!")
    elif status is not None:
        print(f"[ERRO {status}] {resp.get('erro', 'Não foi possível alterar a tarefa.')}")

def excluir_tarefa(cliente):

    # excluir qualquer tarefa: pede o ID da tarefa e envia DELETE /tasks/<id>?usuario=cliente3, exibindo sucesso ([OK]) ou erro ([ERRO] 404)
    id_tarefa = input("Digite o id correspondente a tarefa que deseja excluir: ").strip()
    status, resp = enviar_requisicao(f"/tasks/{id_tarefa}?usuario={cliente}", "DELETE")
    if status == 200:
        print("[OK] Tarefa excluída com sucesso!")
    elif status is not None:
        print(f"[ERRO {status}] {resp.get('erro', 'Não foi possível excluir a tarefa.')}")

def verificar_status():
    
    # verificar status do servidor: consulta GET /status para confirmar se o servidor está online
    status, resp = enviar_requisicao("/status", "GET")
    if status == 200:
        print(f"[OK] {resp.get('mensagem')}")

# --- MENU INTERATIVO ---
def menu(cliente):

    # em loop (while True)
    while True:

        # exibe as opções do painel administrativo (1 - Listar todas as tarefas, 2 - Alterar estado de tarefa, 3 - Excluir tarefa, 4 - Status do servidor, 5 - Sair)
        print(f"\nMenu de opções ({cliente}):\n")
        print("1 - Listar todas as tarefas\n")
        print("2 - Alterar estado de tarefa\n")
        print("3 - Excluir tarefa\n")
        print("4 - Status de servidor\n")
        print("5 - Sair\n")
        opcao = input("Opção escolhida: ").strip()


        # lê a escolha do administrador e chama a função correspondente
        match opcao:
            case "1":
                listar_todas_tarefas(cliente)
            case "2":
                alterar_estado(cliente)
            case "3":
                excluir_tarefa(cliente)
            case "4":
                verificar_status()
            case "5":
                break # sair encerrando o loop e fechando o programa
            case _:
                print("Digite uma entrada plausível")
        

# --- EXECUÇÃO PRINCIPAL ---
# chama a função do menu quando o arquivo for executado diretamente (if __name__ == "__main__":)
if __name__ == "__main__":
    main()