import socket

from fastapi import FastAPI

app = FastAPI(title="Minha primeira API no Docker")


@app.get("/")
def raiz():
    return {
        "mensagem": "Olá! Esta API está rodando dentro de um container.",
        # O hostname de um container é o ID dele: cada container novo terá um diferente.
        "container": socket.gethostname(),
    }
