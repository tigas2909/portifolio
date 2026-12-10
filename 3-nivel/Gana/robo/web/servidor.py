import uvicorn

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pathlib import Path

from .rotas import router
from .websocket import router as ws_router
from ..config.config import RESUMO_PDF

from ..config.configSecurity import (
    HOST,
    PORTA,
    SSL_KEY,
    SSL_CERT
)

app = FastAPI(
    title="Sistema IHC",
    version="1.0.0"
)

app.include_router(router)
app.include_router(ws_router)
RESUMO_PDF.mkdir(parents=True, exist_ok=True)
app.mount("/pdf", StaticFiles(directory=RESUMO_PDF), name="pdf")

PASTA_WEB = Path(__file__).resolve().parent


@app.get("/")
def inicio():
    return RedirectResponse(url="/aluno/")


@app.get("/api/status")
def status():
    return {
        "online": True,
        "mensagem": "Servidor funcionando"
    }


app.mount(
    "/aluno",
    StaticFiles(
        directory=PASTA_WEB / "aluno",
        html=True
    ),
    name="aluno"
)

app.mount(
    "/professor",
    StaticFiles(
        directory=PASTA_WEB / "professor",
        html=True
    ),
    name="professor"
)


def iniciar_servidor():

    if not SSL_KEY.is_file():
        raise FileNotFoundError("Chave SSL não encontrada.")

    if not SSL_CERT.is_file():
        raise FileNotFoundError("Certificado SSL não encontrado.")

    uvicorn.run(
        app,
        host=HOST,
        port=PORTA,
        ssl_keyfile=str(SSL_KEY),
        ssl_certfile=str(SSL_CERT)
    )


if __name__ == "__main__":
    iniciar_servidor()