from pathlib import Path
from dotenv import load_dotenv

# ==================== DIRETORIOS ====================

RAIZ = Path(__file__).resolve().parents[2]

load_dotenv(RAIZ / ".env")

DIRETORIO_MODELOS = RAIZ / "modelos"

# ==================== MODELOS VOSK ====================

MODELOS_VOSK = {
    "pt": DIRETORIO_MODELOS / "vosk-model-pt-fb-v0.1.1-20220516_2113"
}

IDIOMA_PADRAO = "pt"

# ==================== CONFIGURACOES DE AUDIO ====================

TAXA_AMOSTRAGEM = 16000
CANAIS_AUDIO = 1
TIPO_AUDIO = "int16"
DISPOSITIVO_AUDIO = 13

# ==================== TEMPOS DE CAPTURA ====================

INTERVALO_CAPTURA_MS = 100
TEMPO_IDENTIFICACAO = 5

BLOCO_AUDIO = round(
    TAXA_AMOSTRAGEM * INTERVALO_CAPTURA_MS / 1000
)

# ==================== FILA DE AUDIO ====================

TAMANHO_FILA = 32
TIMEOUT_FILA = 0.1

# ==================== DEBUG ====================

DEBUG_AUDIO = False