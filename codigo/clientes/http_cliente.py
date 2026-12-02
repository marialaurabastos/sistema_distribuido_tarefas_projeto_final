# vai definir o endereço do servidor, criar a função generica de envio de requisições (GET, POST, PUT, DELETE) e tratar os erros http ou quedas de rede/servidor (try/except?)

# --- IMPORTAÇÕES ---
# importa json para converter dicionários em texto JSON e vice-versa
# importa Request, urlopen (de urllib.request) e HTTPError, URLError (de urllib.error)

# --- CONFIGURAÇÃO DO SERVIDOR ---
# define a URL base do servidor (ex.: "http://127.0.0.1:5000" nos testes locais ou "http://192.168.50.10:5000" nas VMs)

# --- FUNÇÃO GENÉRICA DE REQUISIÇÃO HTTP ---
# recebe rota (ex.: "/tasks"), metodo (padrão "GET") e dados (opcional, dicionário Python)
# monta a URL completa juntando SERVIDOR_URL + rota
# se dados não for None:
# converte dados para string JSON e codifica em bytes UTF-8
# adiciona o cabeçalho "Content-Type": "application/json"
# cria o objeto Request com url, data, headers e method
# dentro de um bloco try:
# abre a conexão com urlopen(..., timeout=5)
# lê e decodifica a resposta em UTF-8, converte de JSON para Python e retorna (status, dados_resposta)
# captura HTTPError (erros 400, 403, 404 do servidor):
# lê o corpo do erro devolvido pelo servidor, converte de JSON e retorna (erro.code, dados_erro)
# captura (URLError, OSError) (falha de rede ou servidor desligado)
# exibe mensagem de falha de conexão no terminal e retorna (None, None)