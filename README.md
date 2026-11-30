# GAC129 — Sistema Distribuído de Gerenciamento de Tarefas (Grupo 03)

# Alunos responsáveis
- José Gomes - 
- Maria Laura Bastos - [@marialaurabastos](https://github.com/marialaurabastos)
- Matheus Henrique Fonseca - [@Matheus-hfr](https://github.com/Matheus-hfr)
- Victor Campos - 

## 1. Infraestrutura (Rede Interna `lab-sd`)
- **servidor:** `192.168.50.10` (Porta `5000` / Python 3.14 + Flask)
- **cliente1:** `192.168.50.11` (Cliente comum — Python padrão)
- **cliente2:** `192.168.50.12` (Cliente comum — Python padrão)
- **cliente3:** `192.168.50.13` (Cliente administrador — Python padrão)

## 2. Decisões de Projeto (Etapa 1)
- **Representação da tarefa (JSON):** `id` (int), `titulo` (str), `estado` (`"pendente"` ou `"concluída"`), `dono` (`"cliente1"` ou `"cliente2"`).
- **Persistência:** SQLite (`tarefas.db`) no servidor, garantindo compartilhamento seguro entre requisições simultâneas dos clientes.
- **Identificação:** Cada requisição envia o parâmetro `usuario` (`cliente1`, `cliente2` ou `cliente3`).
- **Permissões:**
  - `cliente1` e `cliente2` listam e alteram apenas as tarefas cujo `dono` seja igual ao seu `usuario`.
  - `cliente3` lista todas as tarefas do sistema e pode alterar o estado de qualquer tarefa.
- **Códigos HTTP de resposta:** `200` (sucesso), `201` (criado), `400` (dado inválido), `403` (sem permissão), `404` (tarefa não encontrada).

## 3. Endpoints da API REST
- `POST /tarefas` — Cadastra tarefa (`{"titulo": "...", "usuario": "cliente1"}`)
- `GET /tarefas?usuario=<nome>` — Lista tarefas conforme permissão
- `PUT /tarefas/<id>` — Atualiza estado (`{"estado": "concluída", "usuario": "cliente1"}`)
