================================================================================
GAC129 — Sistema Distribuído de Gerenciamento de Tarefas (Grupo 03)
Turma: 73A | Data: 07/12/2026
================================================================================

ALUNOS RESPONSÁVEIS
- José Gomes - @josegoms (https://github.com/josegoms)
- Maria Laura Bastos - @marialaurabastos (https://github.com/marialaurabastos)
- Matheus Henrique Fonseca - @Matheus-hfr (https://github.com/Matheus-hfr)
- Victor Campos - @victor531-07 (https://github.com/victor531-07)

--------------------------------------------------------------------------------
1. AMBIENTE E INFRAESTRUTURA (REDE INTERNA lab-sd)
--------------------------------------------------------------------------------
- Virtualizador: Oracle VirtualBox (computador físico hospedeiro)
- Sistema Operacional: Alpine Linux com interface gráfica Xfce
- Linguagem: Python 3.14.4 em todas as máquinas virtuais
- Base de configuração: Ambiente de rede interna (lab-sd, sub-rede 192.168.50.0/24),
  resolução de nomes via /etc/hosts e chaves SSH configurados conforme o roteiro
  do Pré-Projeto (Parte 1).
- Conta de usuário operacional: aluno
- Diretório do projeto nas VMs: /home/aluno/projeto-sd

Máquinas Virtuais e Papéis:
- servidor (192.168.50.10): Porta TCP 5000 / Python 3.14.4 + Flask (em .venv)
- cliente1 (192.168.50.11): Cliente comum — Python 3.14.4 padrão
- cliente2 (192.168.50.12): Cliente comum — Python 3.14.4 padrão
- cliente3 (192.168.50.13): Cliente administrador — Python 3.14.4 padrão

--------------------------------------------------------------------------------
2. PREPARAÇÃO DOS ARQUIVOS E DEPENDÊNCIAS
--------------------------------------------------------------------------------
- Na VM servidor:
  * Ambiente virtual Python criado em /home/aluno/projeto-sd/.venv com o pacote
    Flask instalado (pip install flask).
  * Arquivos posicionados em /home/aluno/projeto-sd/:
    - app.py (inicialização do servidor Flask e mapeamento das rotas HTTP)
    - controllers.py (regras de negócio, validações e controle de permissão)
    - database.py (leitura e gravação thread-safe no arquivo tasks.json)

- Nas VMs cliente1 e cliente2:
  * Utilizam apenas módulos da biblioteca padrão do Python 3 (urllib, json, sys),
    dispensando instalação de pacotes externos ou ativação de ambiente virtual.
  * Arquivos posicionados em /home/aluno/projeto-sd/:
    - http_cliente.py
    - cliente_comum_main.py

- Na VM cliente3 (administrador):
  * Utiliza apenas módulos da biblioteca padrão do Python 3.
  * Arquivos posicionados em /home/aluno/projeto-sd/:
    - http_cliente.py
    - cliente_admin_main.py

--------------------------------------------------------------------------------
3. DECISÕES DE PROJETO E CONFIGURAÇÃO
--------------------------------------------------------------------------------
- Endereçamento: O servidor escuta em 0.0.0.0 na porta 5000 (acessível na rede
  interna por http://192.168.50.10:5000). A constante SERVIDOR_URL no arquivo
  http_cliente.py de todos os clientes aponta para esse endereço.
- Modelo da tarefa (JSON):
  * id (int): identificador numérico sequencial único
  * titulo (str): descrição da tarefa
  * estado (str): "pendente" (padrão ao criar) ou "concluida"
  * responsavel (str): "cliente1" ou "cliente2"
- Identificação e Permissões:
  * Toda requisição informa o usuario ("cliente1", "cliente2" ou "cliente3").
  * cliente1 e cliente2 cadastram tarefas e listam, alteram ou excluem apenas as
    tarefas cujo responsavel seja igual ao seu usuario.
  * cliente3 (administrador) lista todas as tarefas do sistema e pode alterar o
    estado ou excluir qualquer tarefa, independentemente de quem a cadastrou.
- Códigos HTTP adotados:
  * 200 (sucesso), 201 (recurso criado), 400 (dado inválido), 403 (sem permissão)
    e 404 (tarefa inexistente).

--------------------------------------------------------------------------------
4. CONTRATO DAS ROTAS HTTP (API REST)
--------------------------------------------------------------------------------
- GET /status
  Verifica se o servidor está ativo e retorna {"mensagem": "Servidor de tarefas funcionando!"} (200).
- POST /tasks
  Recebe {"titulo": "...", "usuario": "cliente1"} -> Cria a tarefa com estado inicial
  "pendente" e retorna 201 (ou 400/403).
- GET /tasks?usuario=<nome>
  Retorna lista JSON de tarefas filtrada conforme a permissão do usuário (200 ou 400).
- PUT /tasks/<id>
  Recebe {"estado": "concluida", "usuario": "cliente1"} -> Atualiza o estado da
  tarefa e retorna 200 (ou 400/403/404).
- DELETE /tasks/<id>?usuario=<nome>
  Remove a tarefa informada caso o usuário tenha permissão e retorna 200 (ou 400/403/404).

--------------------------------------------------------------------------------
5. INSTRUÇÕES DE EXECUÇÃO (ORDEM OBRIGATÓRIA)
--------------------------------------------------------------------------------
Ligue as 4 VMs, acesse cada uma com o usuário "aluno" e abra um terminal:

Passo 1 — Iniciar o servidor (VM servidor - DEVE SER INICIADO PRIMEIRO):
  cd /home/aluno/projeto-sd
  . .venv/bin/activate
  python app.py

Passo 2 — Iniciar o Cliente Comum 1 (VM cliente1):
  cd /home/aluno/projeto-sd
  python3 cliente_comum_main.py cliente1

Passo 3 — Iniciar o Cliente Comum 2 (VM cliente2):
  cd /home/aluno/projeto-sd
  python3 cliente_comum_main.py cliente2

Passo 4 — Iniciar o Cliente Administrador (VM cliente3):
  cd /home/aluno/projeto-sd
  python3 cliente_admin_main.py

--------------------------------------------------------------------------------
6. DADOS E PERSISTÊNCIA
--------------------------------------------------------------------------------
- As tarefas são persistidas no servidor no arquivo "tasks.json", gerado
  automaticamente dentro de /home/aluno/projeto-sd/ no primeiro cadastro.
- Concorrência: O módulo database.py utiliza threading.Lock() para garantir
  exclusão mútua nas operações de leitura e escrita, evitando corrupção de dados
  quando cliente1 e cliente2 enviam requisições simultaneamente.
- Reiniciar base de dados: Para iniciar uma nova demonstração com a lista vazia,
  encerre o servidor e remova o arquivo antes de reiniciá-lo:
  rm -f /home/aluno/projeto-sd/tasks.json

--------------------------------------------------------------------------------
7. TESTES E LIMITAÇÕES
--------------------------------------------------------------------------------
- Como repetir os testes:
  1) Com as 4 VMs em execução, cadastre tarefas no cliente1 e no cliente2 (opção 1).
  2) Compare a listagem isolada no cliente1 (opção 2) com a listagem global no
     cliente3 (opção 1).
  3) Conclua tarefas pelo cliente1 (opção 3), pelo cliente2 (opção 3) e altere
     estados