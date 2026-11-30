# GAC129 — Sistema Distribuído de Gerenciamento de Tarefas (Grupo 03)

# Alunos responsáveis
- José Gomes - 
- Maria Laura Bastos - [@marialaurabastos](https://github.com/marialaurabastos)
- Matheus Henrique Fonseca - [@Matheus-hfr](https://github.com/Matheus-hfr)
- Victor Campos - 

## 1. Infraestrutura (Rede Interna `lab-sd`)
- **servidor:** `192.168.50.10` (Porta `5000` / Python 3.14.4 + Flask)
- **cliente1:** `192.168.50.11` (Cliente comum — Python 3.14.4 padrão)
- **cliente2:** `192.168.50.12` (Cliente comum — Python 3.14.4 padrão)
- **cliente3:** `192.168.50.13` (Cliente administrador — Python 3.14.4 padrão)

## 2. Decisões de Projeto (Etapa 1)
- **Modelo da tarefa (JSON):** `id` (int), `titulo` (str), `estado` (`"pendente"` ou `"concluída"`), `dono` (`"cliente1"` ou `"cliente2"`).
- **Armazenamento:** Arquivo `tarefas.json` no servidor, protegido com `threading.Lock()` para evitar conflito quando `cliente1` e `cliente2` enviarem pedidos ao mesmo tempo.
- **Identificação e Permissões:**
  - Todo pedido informa o `usuario` (`cliente1`, `cliente2` ou `cliente3`).
  - `cliente1` e `cliente2` listam e alteram apenas as tarefas cujo `dono` seja igual ao seu `usuario`.
  - `cliente3` lista todas as tarefas do sistema e pode alterar o estado de qualquer tarefa.
- **Códigos HTTP:** `200` (sucesso), `201` (criado), `400` (dado inválido), `403` (sem permissão), `404` (tarefa inexistente).

<<<<<<< HEAD
## 3. Contrato das Rotas HTTP (API REST)
- `POST /tarefas` — Envia `{"titulo": "...", "usuario": "cliente1"}` -> Cria tarefa e retorna `201`.
- `GET /tarefas?usuario=<nome>` — Retorna lista JSON de tarefas filtrada conforme permissão (`200`).
- `PUT /tarefas/<id>` — Envia `{"estado": "concluída", "usuario": "cliente1"}` -> Atualiza estado e retorna `200` (ou `403`/`404`).
=======
## 3. Endpoints da API REST
- `POST /tarefas` — Cadastra tarefa (`{"titulo": "...", "usuario": "cliente1"}`)
- `GET /tarefas?usuario=<nome>` — Lista tarefas conforme permissão
- `PUT /tarefas/<id>` — Atualiza estado (`{"estado": "concluída", "usuario": "cliente1"}`)
>>>>>>> b47cc2c5f6282459e1c18f748a3532e94ebe27cd
