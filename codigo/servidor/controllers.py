from flask import request, jsonify
from database import read_tasks, record_tasks

# --- LÓGICAS DAS OPERAÇÕES ---

#--- CRIA TAREFA ---
def create_tasks():
    data = request.get_json(silent=True) or {} #evita que a rota seja chamada sem um json valido
    title = data.get("titulo")
    user = data.get("usuario")

    if not title:
        return jsonify({"erro": "Adicione um título válido"}), 400 #400 - bad request
    if user not in ["cliente1", "cliente2"]:
        return jsonify({"erro": "Usuário não é valido"}), 403 #403 - forbidden
    
    tasks = read_tasks()
    new_id = max((t["id"] for t in tasks), default=0) + 1
    new_task = {
        "id": new_id,
        "titulo": title,
        "estado": "pendente",
        "responsavel": user
    }

    tasks.append(new_task)
    record_tasks(tasks)
    return jsonify(new_task), 201 #201 - created

# --- LE TAREFAS ---
def get_tasks():
    user = request.args.get("usuario")

    if user not in ["cliente1", "cliente2", "cliente3"]:
        return jsonify({"erro": "Usuário inválido"}), 400  
    
    tasks = read_tasks()

    if user == "cliente3":
        return jsonify(tasks), 200 #200 - OK
    if user == "cliente1" or user == "cliente2":
        user_tasks = [t for t in tasks if t["responsavel"] == user]
        return jsonify(user_tasks), 200

#--- EDITA TAREFA ---   
def update_tasks(task_id):
    data = request.get_json(silent=True) or {}
    user = data.get("usuario")
    status = data.get("estado")

    if user not in ["cliente1", "cliente2", "cliente3"] or status not in ["pendente", "concluida"]:
        return jsonify({"erro": "Usuário inválido"}), 400 

    tasks = read_tasks()

    for t in tasks:
        if t["id"] == task_id:
        #apenas o cliente3 tem permissão para editar tarefas
            if user != "cliente3" and t["responsavel"] != user:
                return jsonify({"erro": "Sem permissão para alterar esta tarefa"}), 403

            #atualiza o estado da tarefa
            t["estado"] = status
            record_tasks(tasks)
            return jsonify(t), 200

    #caso o id não exista 
    return jsonify({"erro": "Tarefa não encontrada"}), 404 #404 - not found

#--- OPCIONAL: DELETA TAREFA ---
def delete_tasks(task_id):
    user = request.args.get("usuario")

    if user not in ["cliente1", "cliente2", "cliente3"]:
        return jsonify({"erro": "Usuário inválido"}), 400 

    tasks = read_tasks()

    for t in tasks:
        if t["id"] == task_id:
        #apenas o cliente3 tem permissão para excluir tarefas            
            if user != "cliente3" and t["responsavel"] != user:
                 return jsonify({"erro": "Sem permissão para deletar esta tarefa"}), 403

            tasks.remove(t)
            record_tasks(tasks)
            return jsonify({"mensagem": f"Tarefa {task_id} excluída com sucesso!"}), 200
        
    #caso o id não exista 
    return jsonify({"erro": "Tarefa não encontrada"}), 404           

