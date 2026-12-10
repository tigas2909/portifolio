import os
import json
from pathlib import Path

from google import genai
from google.genai import types
from ..config.config import(
    GEMINI_API_KEY,
    GEMINI_MODEL,
    RESUMO_IA,
    TRANSCRICOES
)

def gerar_resumo(nome_arquivo: str) -> str:

    if not GEMINI_API_KEY:
        raise ValueError("Chave do Gemini não encontrada.")

    # Localizar a transcrição
    caminho = TRANSCRICOES / Path(nome_arquivo).name

    # Ler o JSON da aula
    with caminho.open("r", encoding="utf-8") as arquivo:
        aula = json.load(arquivo)

    if not aula.get("legendas"):
        raise ValueError("A aula não possui legendas.")

    # Ler as instruções do Gemini
    contexto = RESUMO_IA.read_text(encoding="utf-8")

    # Converter o dicionário para JSON em texto
    dados = json.dumps(aula, ensure_ascii=False)

    # Enviar os dados ao Gemini
    with genai.Client(api_key=GEMINI_API_KEY) as cliente:

        resposta = cliente.models.generate_content(
            model=GEMINI_MODEL,
            contents=dados,
            config=types.GenerateContentConfig(
                system_instruction=contexto,
                temperature=0.2
            )
        )

    # Verificar a resposta
    if not resposta.text:
        raise ValueError("O Gemini não retornou um resumo.")

    # Obter o texto gerado
    resumo = resposta.text.strip()

    return resumo