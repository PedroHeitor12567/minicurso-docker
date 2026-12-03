import os
import socket
import time

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel

DATABASE_URL = os.environ["DATABASE_URL"]


def conectar(tentativas: int = 10, espera: int = 2) -> psycopg.Connection:
    """Conecta ao banco tentando várias vezes.

    Mesmo com depends_on + healthcheck no Compose, o banco pode reiniciar
    ou demorar. Uma aplicação real precisa saber esperar (retry).
    """
    for tentativa in range(1, tentativas + 1):
        try:
            return psycopg.connect(DATABASE_URL, autocommit=True)
        except psycopg.OperationalError as erro:
            print(f"Banco indisponível (tentativa {tentativa}/{tentativas}): {erro}", flush=True)
            time.sleep(espera)
    raise RuntimeError("Não foi possível conectar ao banco de dados.")


with conectar() as conn:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS tarefas (id SERIAL PRIMARY KEY, titulo TEXT NOT NULL)"
    )

app = FastAPI(title="API de Tarefas — Minicurso Docker")


class NovaTarefa(BaseModel):
    titulo: str


@app.get("/")
def raiz():
    return {"mensagem": "API rodando!", "container": socket.gethostname()}


@app.get("/tarefas")
def listar_tarefas():
    with conectar() as conn:
        linhas = conn.execute("SELECT id, titulo FROM tarefas ORDER BY id").fetchall()
    return [{"id": id_, "titulo": titulo} for id_, titulo in linhas]


@app.post("/tarefas", status_code=201)
def criar_tarefa(tarefa: NovaTarefa):
    with conectar() as conn:
        id_ = conn.execute(
            "INSERT INTO tarefas (titulo) VALUES (%s) RETURNING id", (tarefa.titulo,)
        ).fetchone()[0]
    return {"id": id_, "titulo": tarefa.titulo}
