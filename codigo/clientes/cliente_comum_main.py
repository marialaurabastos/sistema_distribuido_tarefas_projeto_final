# interface interativa (menu, input, print) para os clientes comuns (1 e 2)

# --- IMPORTAÇÕES ---
# importa sys (para ler argumento opcional do terminal, ex.: python comum_main.py cliente1)
# importa a função enviar_requisicao do módulo http_cliente
import sys
from http_cliente import enviar_requisicao

# --- IDENTIFICAÇÃO INICIAL ---
def main():

    # verifica se o usuário ("cliente1" ou "cliente2") foi passado via argumento no terminal (sys.argv)
    cliente = sys.arg[1] if len(sys.argv) > 1 else None

    # se não foi passado, pergunta via input() até receber um identificador válido ("cliente1" ou "cliente2")
    while cliente not in ["cliente1", "cliente2"]:

        cliente = input("Digite o seu acesso:")
    
    menu(cliente)

# --- FUNÇÕES DAS OPERAÇÕES DO CLIENTE COMUM ---
def cadastrar_tarefa(cliente):

    # cadastrar tarefa: pede o título via input(), envia POST /tasks com {"titulo": ..., "usuario": usuario} e exibe [OK] (201) ou [ERRO]
    titulo = print("Digite o titulo da sua tarefa: ") 
    status = enviar_requisicao("/tasks", "POST", {"titulo": titulo, "usuario": cliente})
    print("[OK]" if status[0] == "201" else "[ERRO]")

def listar_tarefas(cliente):

    # listar minhas tarefas: envia GET /tasks?usuario=<usuario> e exibe formatado (ID, Título e Estado) apenas as tarefas deste cliente
    tarefas = enviar_requisicao(f"/tasks?usuario=<{cliente}>", "GET")

    print("Tarefas cadastradas:\n")
    if tarefas[1]:
        for tarefa in tarefas[1]:
            print(f"ID: {tarefa.id} | Titulo: {tarefa.titulo} | Estado: {tarefa.estado}")

def concluir_tarefa(cliente):

    # concluir tarefa: pede o ID da tarefa via input(), envia PUT /tasks/<id> com {"usuario": usuario, "estado": "concluida"} e exibe [OK] (200) ou [ERRO] (403/404)
    id = input("Digite o id correspondente a tarefa que deseja concluir: ")
    status = enviar_requisicao(f"/tasks/<{id}>", "PUT", {"usuario": cliente, "estado": "concluida"})
    if status[0] == "200":
        print("[OK]")
    elif status[0] in ["403", "404"]:
        print("[ERRO]")

def excluir_tarefa(cliente):
    
    # excluir tarefa: pede o ID da tarefa via input(), envia DELETE /tasks/<id>?usuario=<usuario> e exibe [OK] (200) ou [ERRO] (403/404)
    id = input("Digite o id correspondente a tarefa que deseja excluir: ")
    status = enviar_requisicao(f"/tasks/<{id}>?usuario=<{cliente}>", "DELETE")
    if status[0] == "200":
        print("[OK]")
    elif status[0] in ["403", "404"]:
        print("[ERRO]")

# --- MENU INTERATIVO ---
def menu(cliente):

    # em loop (while True)
    while True:

        # exibe o cabeçalho com o nome do usuário logado e as opções (1 - Cadastrar tarefa, 2 - Listar minhas tarefas, 3 - Concluir tarefa, 4 - Excluir tarefa, 5 - Sair)
        print("Menu de opções:\n")
        print("1 - Cadastrar tarefa\n")
        print("2 - Listar minhas tarefas\n")
        print("3 - Concluir tarefa\n")
        print("4 - Excluir tarefa\n")
        print("5 - Sair\n")
        opcao = input("Opção escolhida: ")

        # lê a escolha e chama a função correspondente
        match opcao:
            case "1":
                cadastrar_tarefa(cliente)
            case "2":
                listar_tarefas(cliente)
            case "3":
                concluir_tarefa(cliente)
            case "4":
                excluir_tarefa(cliente)
            case "5":
                break # sair encerrando o loop e fechando o programa
            case _:
                print("Digite uma entrada plausível")
        

# --- EXECUÇÃO PRINCIPAL ---
# chama a função do menu quando o arquivo for executado diretamente (if __name__ == "__main__":)
if __name__ == "__main__":
    main()