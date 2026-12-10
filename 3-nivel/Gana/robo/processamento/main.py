from threading import Thread
from queue import Empty

from ..reconhecimento.vosk import (
    reconhecer_audio,
    parar_audio,
    fila_audio
)


thread_audio = None


def iniciar_processamento(callback_legenda):

    global thread_audio

    if thread_audio is not None:
        if thread_audio.is_alive():
            return False

    # Limpar áudio de sessões anteriores
    while True:

        try:
            fila_audio.get_nowait()

        except Empty:
            break

    parar_audio.clear()

    thread_audio = Thread(
        target=reconhecer_audio,
        args=(callback_legenda,),
        daemon=True
    )

    thread_audio.start()

    return True


def finalizar_processamento():

    global thread_audio

    if thread_audio is None:
        return False

    parar_audio.set()

    thread_audio.join()

    thread_audio = None

    return True