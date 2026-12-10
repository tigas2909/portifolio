from pathlib import Path
from ..config.config import RESUMO


def salvar_resumo(nome_arquivo: str, resumo: str):
    nome = Path(nome_arquivo).stem
    caminho = RESUMO / f"{nome}.txt"

    RESUMO.mkdir(parents=True, exist_ok=True)

    caminho.write_text(resumo, encoding="utf-8")

    return caminho