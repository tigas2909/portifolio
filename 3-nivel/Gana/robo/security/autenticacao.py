import hashlib
import hmac
import secrets
import time
from fastapi import Header, HTTPException, Request
from ..config.configSecurity import CHAVE_WEB

COOKIE = "ihc_professor"

def ler_chave():
    try:
        chave = CHAVE_WEB.read_text(encoding="utf-8").strip()
    except OSError:
        chave = ""
    if not chave:
        raise HTTPException(503, "Chave web não configurada ou vazia.")
    return chave

def validar_chave(chave):
    if not secrets.compare_digest(chave.encode(), ler_chave().encode()):
        raise HTTPException(401, "Chave web inválida.")
    return True

def assinatura(valor):
    return hmac.new(ler_chave().encode(), ("ihc-session:" + valor).encode(), hashlib.sha256).hexdigest()

def criar_sessao():
    valor = str(int(time.time()) + 12 * 3600) + "." + secrets.token_hex(16)
    return valor + "." + assinatura(valor)

def verificar_chave(request: Request, chave: str = Header(default="", alias="X-Chave-Web")):
    if chave:
        return validar_chave(chave)
    token = request.cookies.get(COOKIE, "")
    try:
        valor, sig = token.rsplit(".", 1)
        if int(valor.split(".")[0]) > time.time() and secrets.compare_digest(sig, assinatura(valor)):
            if request.method not in ("GET", "HEAD"):
                origem = request.headers.get("origin")
                if origem and origem != str(request.base_url).rstrip("/"):
                    raise HTTPException(403, "Origem inválida.")
            return True
    except (ValueError, TypeError):
        pass
    raise HTTPException(401, "Sessão do professor necessária.")
