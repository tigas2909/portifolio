// ==================== CONFIGURAÇÕES ====================

const TAXA_AMOSTRAGEM = 16000;
const INTERVALO_ENVIO_MS = 150;
const BUFFER_PROCESSADOR = 2048;

const TAMANHO_BUFFER = Math.round(
    TAXA_AMOSTRAGEM * INTERVALO_ENVIO_MS / 1000
);


// ==================== ESTADO ====================

let contexto = null;
let microfone = null;
let fonte = null;
let processador = null;

let fila = Promise.resolve();
let falha = null;
let blocosPendentes = 0;


// ==================== ENVIO ====================

function registrarFalha(erro) {

    falha = erro;

    console.error(erro);

    const status = document.getElementById("statusAudio");

    if (status) {
        status.textContent = erro.message;
    }

    microfone?.getTracks().forEach(
        track => track.stop()
    );
}

function enfileirarAudio(pcm, enviar) {

    if (falha) return;

    blocosPendentes++;

    fila = fila
        .then(async () => {
            if (!falha) {
                await enviar(pcm.buffer);
            }
        })
        .catch(registrarFalha)
        .finally(() => {
            blocosPendentes--;
        });
}

// ==================== INICIAR CAPTURA ====================

export async function iniciarCaptura(enviar) {

    if (microfone) {

        if (!falha) return true;
        await finalizarCaptura();
    }

    try {

        if (!navigator.mediaDevices?.getUserMedia) {

            throw new Error(
                "Microfone indisponível: use HTTPS confiável."
            );
        }

        microfone = await navigator.mediaDevices.getUserMedia({

            audio: {
                channelCount: 1,
                echoCancellation: true,
                noiseSuppression: true,
                autoGainControl: true
            },

            video: false
        });

        const Audio =
            window.AudioContext ||
            window.webkitAudioContext;

        contexto = new Audio();

        await contexto.resume();

        fonte = contexto.createMediaStreamSource(microfone);

        processador = contexto.createScriptProcessor(
            BUFFER_PROCESSADOR,
            1,
            1
        );

        fila = Promise.resolve();
        falha = null;
        blocosPendentes = 0;

        let soma = 0;
        let quantidade = 0;
        let fase = 0;

        let buffer = new Int16Array(TAMANHO_BUFFER);
        let posicao = 0;


        // ==================== PROCESSAMENTO PCM ====================

        processador.onaudioprocess = evento => {

            if (falha) return;

            const entrada =
                evento.inputBuffer.getChannelData(0);

            for (const valor of entrada) {

                soma += valor;
                quantidade++;
                fase += TAXA_AMOSTRAGEM;

                if (fase >= contexto.sampleRate) {

                    fase -= contexto.sampleRate;

                    const v = Math.max(
                        -1,
                        Math.min(1, soma / quantidade)
                    );

                    buffer[posicao++] =
                        v < 0
                            ? v * 32768
                            : v * 32767;

                    soma = 0;
                    quantidade = 0;

                    if (posicao >= TAMANHO_BUFFER) {

                        enfileirarAudio(buffer, enviar);

                        buffer = new Int16Array(
                            TAMANHO_BUFFER
                        );

                        posicao = 0;

                        if (falha) break;
                    }
                }
            }
        };


        // ==================== ÁUDIO RESTANTE ====================

        processador.flush = () => {

            if (posicao > 0 && !falha) {

                enfileirarAudio(
                    buffer.slice(0, posicao),
                    enviar
                );

                posicao = 0;
            }
        };


        // ==================== CONEXÃO ====================

        fonte.connect(processador);
        processador.connect(contexto.destination);

        console.log("[ÁUDIO] Captura iniciada");
        console.log("[ÁUDIO] Taxa original:", contexto.sampleRate);
        console.log("[ÁUDIO] Taxa de saída:", TAXA_AMOSTRAGEM);
        console.log("[ÁUDIO] Intervalo:", INTERVALO_ENVIO_MS);

        return true;

    } catch (erro) {

        console.error(erro);

        await finalizarCaptura();

        throw erro;
    }
}


// ==================== FINALIZAR CAPTURA ====================

export async function finalizarCaptura() {

    if (processador) {

        processador.onaudioprocess = null;
        processador.flush?.();
        processador.disconnect();
    }

    fonte?.disconnect();

    microfone?.getTracks().forEach(
        track => track.stop()
    );

    if (contexto && contexto.state !== "closed") {

        await contexto.close();
    }

    await fila;

    contexto = null;
    microfone = null;
    fonte = null;
    processador = null;

    console.log("[ÁUDIO] Captura finalizada");

    return !falha;
}
