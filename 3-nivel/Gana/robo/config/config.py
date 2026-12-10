import os
from dotenv import load_dotenv
from pathlib import Path

# Diretório raiz
RAIZ = Path(__file__).resolve().parents[2]

load_dotenv(RAIZ / ".env")

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

# Email
REMETENTE = os.getenv("REMETENTE")
SENHA = os.getenv("SENHA")

# Diretórios
ARQUIVOS = RAIZ / "arquivos"
CONTEXTO_IA = ARQUIVOS / "contexto_para_Ia"
EMAILS = ARQUIVOS / "emails"
RESUMO = ARQUIVOS / "resumo"
RESUMO_PDF = ARQUIVOS / "resumo_pdf"
TRANSCRICOES = ARQUIVOS / "transcricoes"

# Arquivos importantes
RESUMO_IA = CONTEXTO_IA / "resumo.txt"
CORRETOR_IA = CONTEXTO_IA / "corretor.txt"
URL_API_EMAILS = "https://tigas2909.alwaysdata.net/email_trabalho_ihc/"