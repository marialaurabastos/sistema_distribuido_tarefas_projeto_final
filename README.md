# GAC129 — Sistema Distribuído de Gerenciamento de Tarefas (Grupo 03)

# Alunos responsáveis
- José Gomes - [@josegoms](https://github.com/josegoms)
- Maria Laura Bastos - [@marialaurabastos](https://github.com/marialaurabastos)
- Matheus Henrique Fonseca - [@Matheus-hfr](https://github.com/Matheus-hfr)
- Victor Campos - [@victor531-07](https://github.com/victor531-07)

## 1. Infraestrutura (Rede Interna `lab-sd`)
- **servidor:** `192.168.50.10` (Porta `5000` / Python 3.14.4 + Flask)
- **cliente1:** `192.168.50.11` (Cliente comum — Python 3.14.4 padrão)
- **cliente2:** `192.168.50.12` (Cliente comum — Python 3.14.4 padrão)
- **cliente3:** `192.168.50.13` (Cliente administrador — Python 3.14.4 padrão)

## 2. Decisões de Projeto (Etapa 1)
- **Modelo da tarefa (JSON):** `id` (int), `titulo` (str), `estado` (`"pendente"` ou `"concluida"`), `responsavel` (`"cliente1"` ou `"cliente2"`).
- **Armazenamento:** Arquivo `tasks.json` no servidor (gerenciado pelo módulo `database.py`).
- **Identificação e Permissões:**
  - Todo pedido informa o `usuario` (`cliente1`, `cliente2` ou `cliente3`).
  - `cliente1` e `cliente2` cadastram tarefas e listam, alteram ou excluem apenas as tarefas cujo `responsavel` seja igual ao seu `usuario`.
  - `cliente3` (administrador) lista todas as tarefas do sistema e pode alterar o estado ou excluir qualquer tarefa.
- **Códigos HTTP:** `200` (sucesso), `201` (criado), `400` (dado inválido), `403` (sem permissão), `404` (tarefa inexistente).

## 3. Contrato das Rotas HTTP (API REST)
- `GET /status` — Verifica se o servidor está ativo e retorna `{"mensagem": "Servidor de tarefas funcionando!"}` (`200`).
- `POST /tasks` — Envia `{"titulo": "...", "usuario": "cliente1"}` -> Cria a tarefa com estado inicial `"pendente"` e retorna `201` (ou `400`/`403`).
- `GET /tasks?usuario=<nome>` — Retorna lista JSON de tarefas filtrada conforme permissão (`200` ou `400`).
- `PUT /tasks/<id>` — Envia `{"estado": "concluida", "usuario": "cliente1"}` -> Atualiza o estado da tarefa e retorna `200` (ou `400`/`403`/`404`).
- `DELETE /tasks/<id>?usuario=<nome>` — Remove a tarefa informada caso o usuário tenha permissão e retorna `200` (ou `400`/`403`/`404`).

