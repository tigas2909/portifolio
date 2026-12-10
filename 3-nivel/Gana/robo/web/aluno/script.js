// ==================== CONFIGURAÇÕES ====================

const MODO_TESTE = false;

const ROTA_WEBSOCKET = "/ws";

const INTERVALO_RECONEXAO = 3000;
const INTERVALO_TESTE = 2500;

const FONTE_INICIAL = 24;
const FONTE_MINIMA = 14;
const FONTE_MAXIMA = 64;
const INCREMENTO_FONTE = 2;

const NOMES_MODOS = {
    aula: "Aula em andamento",
    tarefa: "Modo tarefa",
    trabalho: "Modo trabalho",
    destaque: "Modo destaque"
};


// ==================== ELEMENTOS ====================

const $ = id => document.getElementById(id);

const legendas = $("legendas");
const conexao = $("conexao");


// ==================== ESTADO ====================

let tamanhoFonte = FONTE_INICIAL;

let rolagemAutomatica = true;
let primeiraLegenda = true;

let conectado = false;
let aulaAtiva = false;

let aulaId = null;
let parcial = null;

const vistos = new Set();


// ==================== STATUS ====================

function atualizarStatus() {

    conexao.className = "status-conexao " + (
        conectado ? "online" : "offline"
    );

    $("conexao-texto").textContent =
        conectado ? "ONLINE" : "OFFLINE";

    const statusAula = $("status-aula");

    const statusTranscricao =
        $("status-transcricao");

    if (!conectado) {

        statusAula.className =
            "status-aula offline";

        $("status-texto").textContent =
            "OFFLINE";

        statusTranscricao.className =
            "status-transcricao inativo";

        $("transcricao-texto").textContent =
            "Conexão interrompida";

    } else if (aulaAtiva) {

        statusAula.className =
            "status-aula online";

        $("status-texto").textContent =
            "AO VIVO";

        statusTranscricao.className =
            "status-transcricao ativo";

        $("transcricao-texto").textContent =
            "Aula ativa — transcrição disponível";

    } else {

        statusAula.className =
            "status-aula aguardando";

        $("status-texto").textContent =
            "AGUARDANDO";

        statusTranscricao.className =
            "status-transcricao inativo";

        $("transcricao-texto").textContent =
            "Aguardando início da aula";
    }
}


// ==================== ROLAGEM ====================

function rolarLegendas() {

    if (rolagemAutomatica) {

        legendas.scrollTop =
            legendas.scrollHeight;
    }
}


// ==================== LEGENDAS ====================

function prepararLegendas() {

    if (primeiraLegenda) {

        legendas.textContent = "";

        primeiraLegenda = false;
    }
}


function limparParcial() {

    parcial?.remove();

    parcial = null;
}


function atualizarParcial(texto) {

    if (!texto) {

        limparParcial();

        return;
    }

    prepararLegendas();

    // Reutiliza o elemento existente.

    if (!parcial) {

        parcial = document.createElement("p");

        parcial.className = "legenda-parcial";

        legendas.appendChild(parcial);
    }

    if (parcial.textContent === texto) return;

    parcial.textContent = texto;

    rolarLegendas();
}


function adicionarLegenda(texto) {

    limparParcial();

    prepararLegendas();

    const paragrafo = document.createElement("p");

    paragrafo.className = "legenda-definitiva";

    paragrafo.textContent = texto;

    legendas.appendChild(paragrafo);

    rolarLegendas();
}


function limparHistorico() {

    limparParcial();

    vistos.clear();

    primeiraLegenda = true;

    legendas.textContent =
        "Aguardando transcrição...";

    $("pdf").hidden = true;
    $("pdf").removeAttribute("href");

    $("resumo").textContent =
        "O resumo será disponibilizado após a finalização da aula.";
}


// ==================== ACESSIBILIDADE ====================

function configurarAcessibilidade() {

    $("aumentar").onclick = () => {

        tamanhoFonte = Math.min(
            tamanhoFonte + INCREMENTO_FONTE,
            FONTE_MAXIMA
        );

        legendas.style.fontSize =
            tamanhoFonte + "px";
    };


    $("diminuir").onclick = () => {

        tamanhoFonte = Math.max(
            tamanhoFonte - INCREMENTO_FONTE,
            FONTE_MINIMA
        );

        legendas.style.fontSize =
            tamanhoFonte + "px";
    };


    $("contraste").onclick = () => {

        const ativo = document.body.classList.toggle(
            "alto-contraste"
        );

        $("contraste").setAttribute(
            "aria-pressed",
            String(ativo)
        );
    };


    $("rolagem").onclick = () => {

        rolagemAutomatica = !rolagemAutomatica;

        $("rolagem").textContent =
            rolagemAutomatica
                ? "Rolagem automática"
                : "Rolagem manual";

        $("rolagem").setAttribute(
            "aria-pressed",
            String(rolagemAutomatica)
        );

        rolarLegendas();
    };
}


// ==================== ESTADO DA AULA ====================

function atualizarEstado(dados) {

    aulaAtiva = Boolean(dados.ativo);

    if (dados.id && dados.id !== aulaId) {

        aulaId = dados.id;

        limparHistorico();
    }

    if (!aulaAtiva) {

        limparParcial();
    }

    $("professor").textContent =
        "Professor: " + (
            dados.professor || "Não informado"
        );

    $("materia").textContent =
        dados.materia || "Aguardando aula";

    const modo = $("modo");

    modo.className = aulaAtiva
        ? dados.modo
        : "inativo";

    modo.textContent = aulaAtiva
        ? NOMES_MODOS[dados.modo] || dados.modo
        : "Nenhuma aula iniciada";

    atualizarStatus();
}


// ==================== PROCESSAMENTO DO RESUMO ====================

function atualizarProcessamento(dados) {

    $("resumo").textContent =
        dados.status;

    if (!dados.pdf_url) return;

    const url = new URL(
        dados.pdf_url,
        location.origin
    );

    if (url.origin !== location.origin) return;

    const pdf = $("pdf");

    pdf.href = url.href;
    pdf.hidden = false;
}


// ==================== RECEBER MENSAGENS ====================

function receberMensagem(dados) {

    switch (dados.tipo) {

        case "parcial":

            atualizarParcial(dados.texto);

            break;


        case "legenda":

            if (
                dados.id == null
                || !vistos.has(dados.id)
            ) {

                if (dados.id != null) {

                    vistos.add(dados.id);
                }

                adicionarLegenda(dados.texto);
            }

            break;


        case "estado":

            atualizarEstado(dados);

            break;


        case "processamento":

            atualizarProcessamento(dados);

            break;
    }
}


// ==================== CONEXÃO WEBSOCKET ====================

function conectarWebSocket() {

    const protocolo =
        location.protocol === "https:"
            ? "wss"
            : "ws";

    const endereco =
        `${protocolo}://${location.host}${ROTA_WEBSOCKET}`;

    const socket = new WebSocket(endereco);


    socket.onopen = () => {

        conectado = true;
        aulaAtiva = false;

        atualizarStatus();

        console.info("[WS] Conectado");
    };


    socket.onmessage = evento => {

        try {

            const dados = JSON.parse(evento.data);

            receberMensagem(dados);

        } catch (erro) {

            console.error(
                "[WS] Mensagem inválida:",
                erro
            );
        }
    };


    socket.onclose = () => {

        conectado = false;

        limparParcial();

        atualizarStatus();

        console.warn("[WS] Desconectado");

        setTimeout(
            conectarWebSocket,
            INTERVALO_RECONEXAO
        );
    };


    socket.onerror = () => {

        socket.close();
    };
}


// ==================== MODO TESTE ====================

function testarInterface() {

    conectado = true;

    receberMensagem({
        tipo: "estado",
        id: "aula-teste",
        ativo: true,
        professor: "Professor de teste",
        materia: "Interação Humano-Computador",
        modo: "aula"
    });

    const frases = [
        "Bem-vindos à aula de hoje.",
        "Vamos estudar acessibilidade digital.",
        "A tecnologia deve ser acessível a todas as pessoas.",
        "Este sistema realiza a transcrição da aula.",
        "Ao finalizar, será gerado um resumo em PDF."
    ];

    let indice = 0;

    const intervalo = setInterval(() => {

        receberMensagem({
            tipo: "legenda",
            id: indice,
            texto: frases[indice]
        });

        indice++;

        if (indice >= frases.length) {

            clearInterval(intervalo);

            receberMensagem({
                tipo: "estado",
                ativo: false,
                professor: "Professor de teste",
                materia: "Interação Humano-Computador",
                modo: "inativo"
            });
        }

    }, INTERVALO_TESTE);
}


// ==================== INICIALIZAÇÃO ====================

function iniciar() {

    legendas.style.fontSize =
        FONTE_INICIAL + "px";

    configurarAcessibilidade();

    atualizarStatus();

    if (MODO_TESTE) {

        testarInterface();

    } else {

        conectarWebSocket();
    }
}

iniciar();