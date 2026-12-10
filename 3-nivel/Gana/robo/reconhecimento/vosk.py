import json

from queue import Queue, Empty, Full
from threading import Event

from ..config.configAudio import (
    MODELOS_VOSK,
    IDIOMA_PADRAO,
    TAXA_AMOSTRAGEM,
    CANAIS_AUDIO,
    TIPO_AUDIO,
    BLOCO_AUDIO,
    TIMEOUT_FILA,
    TAMANHO_FILA,
    DEBUG_AUDIO
)

# ==================== ESTADO ====================

modelo = None
reconhecedor = None

fila_audio = Queue(maxsize=TAMANHO_FILA)
parar_audio = Event()

# ==================== PREPARACAO ====================

def preparar():
    global modelo, reconhecedor

    from vosk import Model, KaldiRecognizer

    if modelo is None:

        caminho = MODELOS_VOSK[IDIOMA_PADRAO]

        if not caminho.is_dir():
            raise FileNotFoundError(
                f"Modelo Vosk não encontrado: {caminho}"
            )

        print(f"[VOSK] Carregando {caminho}", flush=True)

        modelo = Model(str(caminho))

        print("[VOSK] Modelo carregado", flush=True)

    reconhecedor = KaldiRecognizer(
        modelo,
        TAXA_AMOSTRAGEM
    )

# ==================== RECONHECIMENTO PCM ====================

def reconhecer_pcm(audio):

    if reconhecedor is None:
        preparar()

    if DEBUG_AUDIO:
        print(f"[AUDIO] {len(audio)} bytes", flush=True)

    if reconhecedor.AcceptWaveform(audio):

        resultado = json.loads(
            reconhecedor.Result()
        )

        return resultado.get("text", ""), ""

    parcial = json.loads(
        reconhecedor.PartialResult()
    )

    return "", parcial.get("partial", "")

# ==================== FINALIZACAO ====================

def finalizar_pcm():
    global reconhecedor

    if reconhecedor is None:
        return ""

    resultado = json.loads(
        reconhecedor.FinalResult()
    )

    reconhecedor = None

    return resultado.get("text", "")

# ==================== CAPTURA LOCAL ====================

def reconhecer_audio(callback_legenda):

    import sounddevice as sd

    preparar()
    parar_audio.clear()

    def receber(indata, frames, time, status):

        try:
            fila_audio.put_nowait(bytes(indata))

        except Full:
            pass

    try:

        with sd.RawInputStream(
            samplerate=TAXA_AMOSTRAGEM,
            channels=CANAIS_AUDIO,
            dtype=TIPO_AUDIO,
            blocksize=BLOCO_AUDIO,
            callback=receber
        ):

            while not parar_audio.is_set():

                try:

                    audio = fila_audio.get(
                        timeout=TIMEOUT_FILA
                    )

                    texto, _ = reconhecer_pcm(audio)

                except Empty:
                    continue

                if texto:
                    callback_legenda(texto)

    finally:

        texto = finalizar_pcm()

        if texto:
            callback_legenda(texto)