import json
import os

#guarda o nome do arquivo em uma constante
FILE_NAME = "tasks.json"

#função para mostrar as tarefas
def read_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as archive:
        return json.load(archive)

#função para salvar tarefas
def record_tasks(task_list):
    with open(FILE_NAME,"w", encoding="utf-8") as archive:
        json.dump(task_list, archive, indent=2, ensure_ascii=False) #json.dump() converte o objeto para json e escreve diretamente no arquivo

