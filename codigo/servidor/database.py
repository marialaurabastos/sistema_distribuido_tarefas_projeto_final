import json
import os
import threading

# --- ARMAZENA DADOS --- 
#guarda o nome do arquivo em uma constante
FILE_NAME = "tasks.json"

#cria um cadeado para evitar leitura/escrita simultânea no arquivo
file_lock = threading.Lock()

#função para mostrar as tarefas
def read_tasks():
    with file_lock:
        if not os.path.exists(FILE_NAME):
            return []
        with open(FILE_NAME, "r", encoding="utf-8") as archive:
            return json.load(archive)


#função para salvar tarefas
def record_tasks(task_list):
    with file_lock:
        with open(FILE_NAME, "w", encoding="utf-8") as archive:
            json.dump(task_list, archive, indent=2, ensure_ascii=False)