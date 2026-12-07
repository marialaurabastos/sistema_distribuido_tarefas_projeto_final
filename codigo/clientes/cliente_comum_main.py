# --- IMPORTAÇÕES ---
# importa sys (para ler argumento opcional do terminal, ex.: python comum_main.py cliente1)
# importa a função enviar_requisicao do módulo http_cliente
import sys
from http_cliente import enviar_requisicao

# --- IDENTIFICAÇÃO INICIAL ---
def main():

    # verifica se o usuário ("cliente1" ou "cliente2") foi passado via argumento no terminal (sys.argv)
    cliente = sys.argv[1] if len(sys.argv) > 1 else None

    # se não foi passado, pergunta via input() até receber um identificador válido ("cliente1" ou "cliente2")
    while cliente not in ["cliente1", "cliente2"]:

        cliente = input("Digite o seu acesso: ").strip()
    
    menu(cliente)

# --- FUNÇÕES DAS OPERAÇÕES DO CLIENTE COMUM ---
def cadastrar_tarefa(cliente):

    # cadastrar tarefa: pede o título via input(), envia POST /tasks com {"titulo": ..., "usuario": usuario} e exibe [OK] (201) ou [ERRO]
    titulo = input("Digite o título da sua tarefa: ").strip()
    status, resp = enviar_requisicao("/tasks", "POST", {"titulo": titulo, "usuario": cliente})
    if status == 201:
        print(f"[OK] Tarefa cadastrada com ID {resp['id']}!")
    elif status is not None:
        print(f"[ERRO {status}] {resp.get('erro', 'Não foi possível cadastrar.')}")

def listar_tarefas(cliente):

    # listar minhas tarefas: envia GET /tasks?usuario=<usuario> e exibe formatado (ID, Título e Estado) apenas as tarefas deste cliente
    status, tarefas = enviar_requisicao(f"/tasks?usuario={cliente}", "GET")

    # verifica se o servidor respondeu com sucesso (200) e percorre a lista de dicionários retornada
    if status == 200:
        print("Tarefas cadastradas:\n")
        if not tarefas:
            print("Nenhuma tarefa encontrada.")
        for tarefa in tarefas:
            print(f"ID: {tarefa['id']} | Título: {tarefa['titulo']} | Estado: {tarefa['estado']}")
    elif status is not None:
        print(f"[ERRO {status}] {tarefas.get('erro', 'Erro ao listar tarefas.')}")

def concluir_tarefa(cliente):

    # concluir tarefa: pede o ID da tarefa via input(), envia PUT /tasks/<id> com {"usuario": usuario, "estado": "concluida"} e exibe [OK] (200) ou [ERRO] (403/404)
    id_tarefa = input("Digite o id correspondente à tarefa que deseja concluir: ").strip()
    status, resp = enviar_requisicao(f"/tasks/{id_tarefa}", "PUT", {"usuario": cliente, "estado": "concluida"})
    if status == 200:
        print("[OK] Tarefa concluída com sucesso!")
    elif status is not None:
        print(f"[ERRO {status}] {resp.get('erro', 'Não foi possível concluir a tarefa.')}")

def excluir_tarefa(cliente):
    
    # excluir tarefa: pede o ID da tarefa via input(), envia DELETE /tasks/<id>?usuario=<usuario> e exibe [OK] (200) ou [ERRO] (403/404)
    id_tarefa = input("Digite o id correspondente à tarefa que deseja excluir: ").strip()
    status, resp = enviar_requisicao(f"/tasks/{id_tarefa}?usuario={cliente}", "DELETE")
    if status == 200:
        print("[OK] Tarefa excluída com sucesso!")
    elif status is not None:
        print(f"[ERRO {status}] {resp.get('erro', 'Não foi possível excluir a tarefa.')}")

# --- MENU INTERATIVO ---
def menu(cliente):

    # em loop (while True)
    while True:

        # exibe o cabeçalho com o nome do usuário logado e as opções (1 - Cadastrar tarefa, 2 - Listar minhas tarefas, 3 - Concluir tarefa, 4 - Excluir tarefa, 5 - Sair)
        print(f"\nMenu de opções ({cliente}):\n")
        print("1 - Cadastrar tarefa\n")
        print("2 - Listar minhas tarefas\n")
        print("3 - Concluir tarefa\n")
        print("4 - Excluir tarefa\n")
        print("5 - Sair\n")
        opcao = input("Opção escolhida: ").strip()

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