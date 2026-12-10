import {
    iniciarCaptura,
    finalizarCaptura
} from "./audio.js?v=fix7";


// ==================== CONFIGURAÇÕES ====================

const URL_API = "/api/aula/";
const ROTA_WEBSOCKET = "/ws";

const INTERVALO_RECONEXAO_MS = 2000;

const MODOS = [
    "tarefa",
    "trabalho",
    "destaque"
];


// ==================== ELEMENTOS ====================

const $ = id => document.getElementById(id);


// ==================== ESTADO ====================

let ativa = false;
let ocupado = false;
let modo = "inativo";
let aulaId = null;

const vistos = new Set();


// ==================== COMUNICAÇÃO COM A API ====================

async function post(rota, corpo = {}, audio = false) {

    const resposta = await fetch(URL_API + rota, {

        method: "POST",

        headers: {
            "Content-Type": audio
                ? "application/octet-stream"
                : "application/json"
        },

        body: audio
            ? corpo
            : JSON.stringify(corpo)
    });

    const dados = await resposta.json();

    if (!resposta.ok) {

        throw new Error(
            typeof dados.detail === "string"
                ? dados.detail
                : "Erro na API"
        );
    }

    return dados;
}


// ==================== ATUALIZAÇÃO DA INTERFACE ====================

function atualizar() {

    $("status").textContent =
        ativa ? modo : "Inativo";

    $("status").className =
        ativa ? "ativo" : "inativo";

    $("iniciar-aula").disabled =
        ativa || ocupado;

    $("finalizar-aula").disabled =
        !ativa || ocupado;

    $("professor").disabled =
        ativa || ocupado;

    $("materia").disabled =
        ativa || ocupado;

    $("legenda-manual").disabled =
        !ativa || ocupado;

    $("form-legenda")
        .querySelector("button").disabled =
            !ativa || ocupado;

    $("iniciarAudio").disabled =
        !ativa || ocupado;

    $("pararAudio").disabled =
        !ativa || ocupado;

    atualizarBotoesModos();
}


function atualizarBotoesModos() {

    for (const m of MODOS) {

        $("iniciar-" + m).disabled =
            !ativa || ocupado || modo === m;

        $("finalizar-" + m).disabled =
            !ativa || ocupado || modo !== m;
    }
}


// ==================== CONTROLE DE EXECUÇÃO ====================

async function executar(funcao) {

    if (ocupado) return;

    ocupado = true;

    atualizar();

    try {

        await funcao();

    } catch (erro) {

        console.error(erro);
        alert(erro.message);

    } finally {

        ocupado = false;

        atualizar();
    }
}


// ==================== CONTROLE DE ÁUDIO ====================

async function capturar() {

    const ok = await iniciarCaptura(async pcm => {

        const dados = await post(
            "audio",
            pcm,
            true
        );

        $("statusAudio").textContent =
            "Microfone ativo — bloco enviado: " +
            new Date().toLocaleTimeString();

        return dados;
    });

    $("statusAudio").textContent = ok
        ? "Microfone ativo"
        : "Microfone indisponível ou já ativo";
}


async function pararCaptura() {

    const ok = await finalizarCaptura();

    $("statusAudio").textContent = ok
        ? "Microfone desativado"
        : "Falha no envio de áudio; confira o console";

    return ok;
}


// ==================== CONTROLE DA AULA ====================

async function iniciarAula() {

    const professor =
        $("professor").value.trim();

    const materia =
        $("materia").value.trim();

    await post("iniciar", {
        professor: professor,
        materia: materia
    });

    ativa = true;
    modo = "aula";

    await capturar();
}


async function finalizarAula() {

    await pararCaptura();

    const dados = await post("finalizar");

    ativa = false;
    modo = "inativo";

    alert(dados.status);
}


// ==================== CONTROLE DE MODOS ====================

async function alterarModo(novoModo) {

    await post("modo", {
        modo: novoModo
    });

    modo = novoModo;
}


function configurarBotoesModos() {

    for (const m of MODOS) {

        $("iniciar-" + m).onclick = () => {

            executar(() => alterarModo(m));
        };

        $("finalizar-" + m).onclick = () => {

            executar(() => alterarModo("aula"));
        };
    }
}


// ==================== LEGENDA MANUAL ====================

async function enviarLegendaManual() {

    const texto =
        $("legenda-manual").value.trim();

    if (!texto) return;

    await post("legenda", {
        texto: texto
    });

    $("legenda-manual").value = "";
}


// ==================== HISTÓRICO DE LEGENDAS ====================

function limparHistorico() {

    vistos.clear();

    $("historico-legenda").replaceChildren();

    $("legenda-atual").textContent =
        "Aguardando transcrição...";
}


function adicionarLegenda(dados) {

    if (vistos.has(dados.id)) return;

    vistos.add(dados.id);

    $("legenda-atual").textContent =
        dados.texto;

    const card = document.createElement("div");

    card.className = "card4";

    const tipo = document.createElement("div");

    tipo.className = "tipo normal";
    tipo.textContent = dados.modo;

    const texto = document.createElement("div");

    texto.className = "lgd";
    texto.textContent = dados.texto;

    card.append(tipo, texto);

    const historico = $("historico-legenda");

    historico.append(card);

    historico.scrollTop =
        historico.scrollHeight;
}


// ==================== ESTADO DO SERVIDOR ====================

function atualizarEstado(dados) {

    ativa = dados.ativo;
    modo = dados.modo;

    if (dados.id && dados.id !== aulaId) {

        aulaId = dados.id;

        limparHistorico();
    }

    if (ativa) {

        $("professor").value =
            dados.professor;

        $("materia").value =
            dados.materia;
    }

    atualizar();
}


// ==================== MENSAGENS DO WEBSOCKET ====================

function receberMensagem(dados) {

    switch (dados.tipo) {

        case "estado":

            atualizarEstado(dados);

            break;


        case "parcial":

            if (dados.texto) {

                $("legenda-atual").textContent =
                    dados.texto;
            }

            break;


        case "legenda":

            adicionarLegenda(dados);

            break;
    }
}


// ==================== CONEXÃO WEBSOCKET ====================

function conectar() {

    const protocolo =
        location.protocol === "https:"
            ? "wss"
            : "ws";

    const endereco =
        `${protocolo}://${location.host}${ROTA_WEBSOCKET}`;

    const ws = new WebSocket(endereco);


    ws.onopen = () => {

        console.info("[WS] Conectado");
    };


    ws.onmessage = evento => {

        try {

            const dados = JSON.parse(evento.data);

            receberMensagem(dados);

        } catch (erro) {

            console.error(
                "[WS] Erro ao processar mensagem:",
                erro
            );
        }
    };


    ws.onerror = () => {

        console.error("[WS] Falha na conexão");
    };


    ws.onclose = () => {

        console.warn("[WS] Desconectado");

        setTimeout(
            conectar,
            INTERVALO_RECONEXAO_MS
        );
    };
}


// ==================== EVENTOS DA INTERFACE ====================

function configurarEventos() {

    $("form-aula").onsubmit = evento => {

        evento.preventDefault();

        executar(iniciarAula);
    };


    $("finalizar-aula").onclick = () => {

        executar(finalizarAula);
    };


    $("iniciarAudio").onclick = () => {

        executar(capturar);
    };


    $("pararAudio").onclick = () => {

        executar(pararCaptura);
    };


    $("form-legenda").onsubmit = evento => {

        evento.preventDefault();

        executar(enviarLegendaManual);
    };


    configurarBotoesModos();
}


// ==================== INICIALIZAÇÃO ====================

function iniciar() {

    configurarEventos();

    atualizar();

    conectar();
}

iniciar();
