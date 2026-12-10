import asyncio

from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from ..comandos.comandos import (
    obter_aula_atual,
    obter_modo_atual
)


# ==================== CONFIGURACOES ====================

TIMEOUT_ENVIO = 1.0
MAX_CLIENTES = 100


# ==================== ESTADO ====================

router = APIRouter()

clientes = set()

lock_publicacao = asyncio.Lock()


# ==================== ESTADO DA AULA ====================

def estado():

    aula = obter_aula_atual() or {}

    return {
        "tipo": "estado",
        "ativo": bool(aula),
        "id": aula.get("id"),
        "professor": aula.get("professor", ""),
        "materia": aula.get("materia", ""),
        "modo": obter_modo_atual()
    }


# ==================== ENVIAR MENSAGEM ====================

async def enviar_cliente(cliente, dados):

    try:

        await asyncio.wait_for(
            cliente.send_json(dados),
            timeout=TIMEOUT_ENVIO
        )

    except Exception:

        clientes.discard(cliente)

        try:

            await asyncio.wait_for(
                cliente.close(),
                timeout=TIMEOUT_ENVIO
            )

        except Exception:
            pass


# ==================== PUBLICAR MENSAGEM ====================

async def publicar(dados):

    async with lock_publicacao:

        if not clientes:
            return

        await asyncio.gather(
            *(
                enviar_cliente(cliente, dados)
                for cliente in list(clientes)
            ),
            return_exceptions=True
        )


# ==================== CONEXAO ====================

@router.websocket("/ws")
async def conectar(ws: WebSocket):

    await ws.accept()

    try:

        async with lock_publicacao:

            if len(clientes) >= MAX_CLIENTES:

                await ws.close(code=1013)

                return

            await asyncio.wait_for(
                ws.send_json(estado()),
                timeout=TIMEOUT_ENVIO
            )

            aula = obter_aula_atual() or {}

            historico = list(
                aula.get("legendas", [])
            )

            # Recuperar legendas anteriores.

            for item in historico:

                await asyncio.wait_for(
                    ws.send_json({
                        "tipo": "legenda",
                        "texto": item["legenda"],
                        "modo": item["modo"],
                        "id": item["id"]
                    }),
                    timeout=TIMEOUT_ENVIO
                )

            clientes.add(ws)

        # Manter conexão ativa.

        while True:

            await ws.receive_text()

    except (
        WebSocketDisconnect,
        asyncio.TimeoutError
    ):

        pass

    finally:

        clientes.discard(ws)

        try:
            await ws.close()
        except Exception:
            pass