from google import genai
from google.genai import types

from ..config.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    CORRETOR_IA
)


def corrigir_legenda(legenda: str) -> str:

    if not GEMINI_API_KEY:
        raise ValueError("Chave do Gemini não encontrada.")

    if not legenda.strip():
        return ""

    contexto = CORRETOR_IA.read_text(encoding="utf-8")

    with genai.Client(api_key=GEMINI_API_KEY) as cliente:

        resposta = cliente.models.generate_content(
            model=GEMINI_MODEL,
            contents=legenda,
            config=types.GenerateContentConfig(
                system_instruction=contexto,
                temperature=0.1
            )
        )

    if not resposta.text:
        return legenda

    return resposta.text.strip()