import os
from dotenv import load_dotenv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

load_dotenv(RAIZ.parent / ".env")

# Diretórios
SECURITY = RAIZ / "security"
CERTIFICADOS = SECURITY / "certificados"
ARQUIVOS = RAIZ.parent / "arquivos"

# Certificados
SSL_KEY = CERTIFICADOS / "key.pem"
SSL_CERT = CERTIFICADOS / "cert.pem"

# Autenticação
CHAVE_WEB = RAIZ.parent / "chave_web.txt"

# Servidor
HOST = "0.0.0.0"
PORTA = 8443