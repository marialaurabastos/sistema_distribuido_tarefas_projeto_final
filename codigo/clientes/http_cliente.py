# --- IMPORTAÇÕES ---
# importa json para converter dicionários em texto JSON e vice-versa
# importa Request, urlopen (de urllib.request) e HTTPError, URLError (de urllib.error)
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# --- CONFIGURAÇÃO DO SERVIDOR ---
# define a URL base do servidor (ex.: "http://127.0.0.1:5000" nos testes locais ou "http://192.168.50.10:5000" nas VMs)
SERVIDOR_URL = "http://127.0.0.1:5000"

# --- FUNÇÃO GENÉRICA DE REQUISIÇÃO HTTP ---
# recebe rota (ex.: "/tasks"), metodo (padrão "GET") e dados (opcional, dicionário Python)
def enviar_requisicao(rota, metodo="GET", dados=None):

    # monta a URL completa juntando SERVIDOR_URL + rota
    url_completa = SERVIDOR_URL + rota

    # se dados não for None:

    # converte dados para string JSON e codifica em bytes UTF-8
    dados_json = json.dumps(dados).encode("utf-8") if dados is not None else None

    # adiciona o cabeçalho "Content-Type": "application/json"
    cabecalho = {"Content-Type": "application/json"} if dados_json is not None else {}

    # cria o objeto Request com url, data, headers e method
    requisicao = Request(url_completa, data=dados_json, method=metodo, headers=cabecalho)

    # dentro de um bloco try:
    try:

        # abre a conexão com urlopen(..., timeout=5)
        with urlopen(requisicao, timeout=5) as resposta:

            # lê e decodifica a resposta em UTF-8, converte de JSON para Python e retorna (status, dados_resposta)
            texto = resposta.read().decode("utf-8")
            return resposta.status, (json.loads(texto) if texto else None)
    
    except HTTPError as e: # captura HTTPError (erros 400, 403, 404 do servidor)
        texto_erro = e.read().decode("utf-8")
        try:
            dados_erro = json.loads(texto_erro)
        except json.JSONDecodeError:
            dados_erro = {"erro": e.reason}
        return e.code, dados_erro

    # captura (URLError, OSError) (falha de rede ou servidor desligado)
    except URLError:
        print("\n[ERRO] Falha de conexão com o servidor.")
        return None, None
        # exibe mensagem de falha de conexão no terminal e retorna (None, None)
    
    except OSError:
        print("\n[ERRO] Erro de rede/sistema.")
        return None, None