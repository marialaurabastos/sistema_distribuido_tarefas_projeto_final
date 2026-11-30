from flask import Flask

#cria aplicação web que vai receber as requisições dos clientes pela rede
app = Flask(__name__)

#cria rota chamada /status que responde apenas quando é feito um GET (consulta simples)
@app.get("/status")

#quando o python retornar {"chave": "valor"} o flask transforma em formato JSON e responde com 200 (ok)
def status():
    return {"mensagem": "Servidor de tarefas funcionando!"}

#host 0.0.0.0 aceita conexões vindas de qualquer placa
#port 5000 liga o servidor na porta 5000
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
