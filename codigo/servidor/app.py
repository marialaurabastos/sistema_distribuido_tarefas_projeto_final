from flask import Flask
from controllers import create_tasks, get_tasks, update_tasks, delete_tasks

#cria aplicação web que vai receber as requisições dos clientes pela rede
app = Flask(__name__)

# --- APENAS ROTAS ---
#cria rota chamada /status que responde apenas quando é feito um GET (consulta simples)
@app.get("/status")
def status():
    return {"mensagem": "Servidor de tarefas funcionando!"}

#aponta rotas para as funções do controllers.py
#(/<int:task_id> vai saber exatamente qual tarefa editar)
app.add_url_rule("/tasks", view_func=get_tasks, methods=["GET"])
app.add_url_rule("/tasks", view_func=create_tasks, methods=["POST"])
app.add_url_rule("/tasks/<int:task_id>", view_func=update_tasks, methods=["PUT"])
app.add_url_rule("/tasks/<int:task_id>", view_func=delete_tasks, methods=["DELETE"])

#host 0.0.0.0 aceita conexões vindas de qualquer placa
#port 5000 liga o servidor na porta 5000
if __name__ == "__main__": #sempre ao final do código para não travar o programa
    app.run(host="0.0.0.0", port=5000, debug=False)
