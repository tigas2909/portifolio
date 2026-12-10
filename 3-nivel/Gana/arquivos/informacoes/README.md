<div align="center">

# 🎓 Sistema de Legendagem e Resumo de Aulas

**Acessibilidade educacional com reconhecimento de voz, legendas em tempo real e inteligência artificial.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PHP](https://img.shields.io/badge/PHP-777BB4?logo=php&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Vosk](https://img.shields.io/badge/Vosk-Speech%20Recognition-555555)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare-Tunnel-F38020?logo=cloudflare&logoColor=white)
![Debian](https://img.shields.io/badge/Debian-ARM64-A81D33?logo=debian)
![Status](https://img.shields.io/badge/Status-Protótipo%20funcional-brightgreen)

Projeto acadêmico de Interação Humano-Computador (IHC) — IFPR

</div>

## Sumário

- [Sobre o projeto](#sobre-o-projeto)
- [Funcionalidades e status](#funcionalidades-e-status)
- [Arquitetura](#arquitetura)
- [Funcionamento](#funcionamento)
- [Tecnologias](#tecnologias)
- [Hardware e desempenho](#hardware-e-desempenho)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Instalação e execução](#instalação-e-execução)
- [API e comunicação web](#api-e-comunicação-web)
- [Gerenciamento de destinatários](#gerenciamento-de-destinatários)
- [Testes](#testes)
- [Armazenamento e privacidade](#armazenamento-e-privacidade)
- [Limitações](#limitações)
- [Roadmap](#roadmap)
- [Contexto acadêmico e autores](#contexto-acadêmico-e-autores)

## Sobre o projeto

O sistema busca ampliar a acessibilidade em ambientes educacionais,
especialmente para estudantes com deficiência auditiva ou que necessitam
de recursos visuais e materiais escritos para acompanhar e revisar aulas.

A solução combina reconhecimento de fala, legendas em tempo real exibidas
pelo navegador, organização de conteúdos com inteligência artificial e
distribuição automática de materiais por e-mail.

O processamento de voz é realizado localmente em uma TV Box executando
Debian ARM64, utilizando o Vosk como mecanismo de reconhecimento.
A geração de resumos utiliza o Google Gemini, enquanto o cadastro de
destinatários é mantido em um servidor PHP/MySQL independente.

O projeto foi desenvolvido considerando dispositivos de baixo custo e
recursos computacionais limitados, permitindo a execução do reconhecimento
de voz sem depender de serviços externos de transcrição.

O objetivo é oferecer uma ferramenta complementar de acessibilidade,
não substituir universalmente outros recursos de apoio.

Os resumos devem preservar as orientações do professor e auxiliar o
início das atividades sem fornecer respostas prontas.

## Funcionalidades e status

| Funcionalidade | Situação |
|---|---|
| Comandos textuais e modos de aula | ✅ Implementados e testados |
| Captura de áudio pelo navegador | ✅ Implementada e testada |
| Reconhecimento contínuo com Vosk | ✅ Testado em hardware ARM64 |
| Legendas parciais e definitivas | ✅ Testadas ao vivo |
| WebSocket e interface do professor | ✅ Funcionais |
| Interface do aluno | ✅ Funcional |
| Reconhecimento em português | ✅ Modelo FalaBrasil em utilização |
| Reconhecimento multilíngue | 📋 Expansão futura |
| Transcrição estruturada em JSON | ✅ Implementada e testada |
| Resumo com Gemini | ✅ Implementado e testado |
| Geração de documentos TXT/PDF | ✅ Implementada e testada |
| CRUD PHP/MySQL de destinatários | ✅ Implementado e hospedado |
| Consulta à API externa e envio SMTP | ✅ Integração testada com sucesso |
| Script de inicialização Debian/TV Box | ✅ Execução testada |
| Cloudflare Tunnel | ✅ Acesso externo testado |
| Otimização da latência de transmissão | ✅ Testada |
| Correção contextual de legendas com IA | 📋 Planejada |
| Autenticação e proteção de acessos externos | 🟡 Pendente de consolidação |
| Validação durante aulas completas | 🟡 Pendente |

> **Última atualização: 9 de dezembro de 2026.**
>
> O projeto encontra-se em estágio de protótipo funcional, com
> reconhecimento de voz e distribuição de legendas testados no
> hardware final. A precisão das transcrições e a estabilidade
> durante períodos prolongados permanecem em avaliação.

## Arquitetura

```mermaid
flowchart TD
    P[Professor - navegador] -->|Áudio PCM e comandos| W[FastAPI]
    W --> V[Vosk FalaBrasil]
    V -->|Parcial e definitivo| W
    W -->|WebSocket| P
    W -->|WebSocket| A[Aluno - navegador]
    W --> J[(Transcrição JSON local)]
    J -->|Finalização da aula| G[Google Gemini]
    G --> D[Resumo TXT e PDF]
    W -->|Consulta HTTPS| E[API PHP - HOKAS]
    E --> M[(MySQL - destinatários)]
    C[Painel administrativo PHP] --> M
    D --> S[SMTP]
    E --> S
    S --> R[Destinatários ativos]
```

O FastAPI, o reconhecimento de voz e os arquivos das aulas permanecem
no dispositivo de processamento.

O servidor remoto mantém os destinatários independentemente do estado
da TV Box.

O acesso às interfaces pode ocorrer pela rede local ou externamente
por meio do Cloudflare Tunnel, utilizando HTTPS e WSS.

## Funcionamento

### 1. Início e controle da aula

O professor informa seu nome e a disciplina, inicia a sessão e
autoriza o acesso ao microfone.

Também é possível registrar legendas manualmente e controlar os
modos da aula.

| Modo | Finalidade |
|---|---|
| Aula | Explicações e conteúdo geral |
| Destaque | Informações importantes para revisão |
| Trabalho | Requisitos e orientações de trabalhos |
| Tarefa | Enunciados e instruções de atividades |

A interface textual original utiliza os seguintes comandos:

```text
iniciar aula
finalizar aula
iniciar tarefa
finalizar tarefa
iniciar trabalho
finalizar trabalho
iniciar destaque
finalizar destaque
```

### 2. Captura e reconhecimento

O JavaScript captura o áudio do microfone por meio da Web Audio API,
converte as amostras para PCM mono de 16 bits a 16 kHz e envia os
blocos ao servidor.

A configuração atual foi otimizada para reduzir a latência de
transmissão.

| Parâmetro | Configuração atual |
|---|---|
| Taxa de amostragem | 16.000 Hz |
| Formato | PCM signed 16-bit |
| Canais | 1 — Mono |
| Intervalo nominal de envio | 150 ms |
| Buffer do processador | 2048 amostras |
| Amostras por bloco nominal | 2400 |
| Tamanho nominal do bloco | 4800 bytes |
| Modelo | Vosk FalaBrasil |
| Idioma | Português |

Configuração do frontend:

```javascript
const TAXA_AMOSTRAGEM = 16000;
const INTERVALO_ENVIO_MS = 150;
const BUFFER_PROCESSADOR = 2048;
```

A fila de transmissão preserva a ordem dos blocos enviados ao servidor.

O Vosk mantém um reconhecedor ativo durante a sessão:

- `PartialResult()` fornece hipóteses temporárias.
- `Result()` fornece segmentos definitivos quando o reconhecedor
  identifica um encerramento.
- `FinalResult()` recupera o conteúdo pendente na finalização.

As hipóteses são distribuídas por WebSocket sem aguardar o
processamento da inteligência artificial.

Nos testes ao vivo realizados após a otimização, as legendas
passaram a acompanhar a fala com atraso perceptivo reduzido,
aproximando-se de uma experiência instantânea.

A latência ponta a ponta ainda não foi medida instrumentalmente.

### 3. Interface do aluno

A interface do aluno recebe as legendas produzidas durante a aula
por meio de uma conexão WebSocket.

Entre os recursos disponíveis estão:

- Atualização contínua das legendas.
- Exibição de resultados parciais e definitivos.
- Indicador de estado da aula.
- Ajuste do tamanho do texto.
- Rolagem automática do conteúdo.
- Acesso pelo navegador, sem instalação de aplicativo específico.

### 4. Resumo e documentos

Na finalização da aula, a transcrição é processada pelo Google Gemini.

As instruções do sistema orientam a organização dos conteúdos em:

- Visão geral da aula.
- Conteúdos abordados.
- Destaques.
- Trabalhos.
- Tarefas.
- Orientações do professor.

O resultado é salvo em TXT e formatado em PDF com ReportLab.

A inteligência artificial deve preservar os requisitos apresentados
durante a aula, evitando informações inventadas ou respostas prontas
para atividades acadêmicas.

### 5. Distribuição dos materiais

O Python consulta por HTTPS a API externa de destinatários, que
retorna somente os endereços ativos cadastrados no MySQL.

A função de envio também aceita um destinatário individual.

Os documentos são encaminhados por SMTP, permitindo que os estudantes
recebam o resumo da aula em PDF.

A integração entre geração de documentos, consulta de destinatários
e envio de e-mails foi testada com sucesso.

## Tecnologias

| Camada | Tecnologias |
|---|---|
| Processamento | Python, Vosk, NumPy |
| Captura local opcional | sounddevice |
| API e servidor | FastAPI, Uvicorn, WebSocket |
| Interface web | HTML, CSS, JavaScript, Web Audio API |
| Inteligência artificial | Google Gemini, google-genai |
| Documentos | ReportLab, JSON, TXT |
| Integração de e-mail | requests, SMTP/smtplib |
| Cadastro remoto | PHP, PDO, MySQL, HOKAS |
| Infraestrutura | Debian/Linux, TV Box, Cloudflare Tunnel, Bash |
| Configuração | python-dotenv, variáveis de ambiente |
| Desenvolvimento remoto | SSH, rsync, lsyncd |
| Modelos experimentais | whisper.cpp, Whisper Base e Small quantizados |

O Whisper foi utilizado exclusivamente para testes comparativos de
desempenho e reconhecimento, não sendo uma dependência obrigatória
do sistema atual.

## Hardware e desempenho

### Ambiente de execução

O projeto foi testado em um dispositivo ARM de baixo custo.

| Componente | Especificação |
|---|---|
| Dispositivo | TV Box |
| Processador | Amlogic S905X4 |
| Arquitetura | ARM64 / AArch64 |
| Memória RAM | 2 GB |
| Sistema operacional | Debian 13 — Trixie |
| Processamento de voz | CPU |
| Aceleração por GPU | Não utilizada |
| Conectividade | Ethernet |
| Administração remota | SSH |

### Benchmark de reconhecimento

Foram realizados testes comparativos entre diferentes modelos de
reconhecimento de voz utilizando o mesmo arquivo de áudio
sintetizado em português, com duração de 13,62 segundos.

| Modelo | Tempo de processamento | RTF aproximado | Velocidade |
|---|---:|---:|---:|
| Vosk Small PT | 49,42 s | 3,630 | 0,28x |
| Whisper Base Q5_1 | 7,95 s | 0,584 | 1,71x |
| Whisper Small Q5_1 | 22,29 s | 1,637 | 0,61x |
| **Vosk FalaBrasil** | **5,35 s** | **0,393** | **2,54x** |

O RTF (Real-Time Factor) representa a relação entre o tempo de
processamento e a duração do áudio.

```text
RTF = tempo de processamento / duração do áudio
```

- RTF inferior a 1: processamento mais rápido que a duração do áudio.
- RTF igual a 1: processamento equivalente à duração do áudio.
- RTF superior a 1: processamento mais lento que a duração do áudio.

Os tempos do Vosk correspondem ao reconhecimento sem carregamento
inicial do modelo.

Os tempos do Whisper correspondem ao tempo total informado pelo
CLI, incluindo inicialização.

Portanto, a comparação é indicativa e não representa uma metodologia
de benchmark rigorosamente equivalente.

### Resultados do Vosk FalaBrasil

| Métrica | Resultado |
|---|---:|
| Duração do áudio | 13,62 s |
| Carregamento do modelo | 2,87 s |
| Reconhecimento | 5,35 s |
| Tempo total | 8,22 s |
| RTF | 0,393 |
| Velocidade de reconhecimento | 2,54x |
| Pico de memória do processo | 370,24 MiB |

Em comparação com o Vosk Small PT, o modelo FalaBrasil apresentou,
nesta execução:

- Redução de aproximadamente 89,17% no tempo de reconhecimento.
- Processamento aproximadamente 9,24 vezes mais rápido.
- Melhor reconhecimento de parte dos termos técnicos.
- Consumo de memória compatível com o dispositivo utilizado.

Os resultados representam testes experimentais individuais.
A diferença de desempenho entre os modelos ainda precisa ser
investigada e reproduzida em outras amostras.

### Modelo selecionado

```text
vosk-model-pt-fb-v0.1.1-20220516_2113
```

O modelo foi selecionado por apresentar a melhor combinação
observada de velocidade, consumo de memória e qualidade de
reconhecimento no ambiente testado.

### Otimização da transmissão

| Parâmetro | Configuração anterior | Configuração atual |
|---|---:|---:|
| Intervalo de envio | 250 ms | 150 ms |
| Buffer do processador | 4096 | 2048 |
| Taxa de amostragem | 16 kHz | 16 kHz |
| Frequência nominal de envio | 4 blocos/s | 6,67 blocos/s |

A alteração reduziu em 40% o intervalo nominal de envio dos blocos.

Após a substituição do modelo e a otimização da captura, os testes
ao vivo apresentaram melhora perceptível na fluidez das legendas.

A redução do intervalo de transmissão não representa, isoladamente,
uma redução equivalente na latência total do sistema.

## Estrutura do projeto

Estrutura resumida dos principais componentes:

```text
TRABALHO_IHC_1/
├── arquivos/
│   ├── contexto_para_Ia/
│   │   ├── corretor.txt
│   │   └── resumo.txt
│   ├── informacoes/
│   ├── transcricoes/
│   ├── resumo/
│   └── resumo_pdf/
├── modelos/
│   └── vosk-model-pt-fb-v0.1.1-20220516_2113/
├── robo/
│   ├── base.py
│   ├── comandos/
│   ├── config/
│   │   ├── config.py
│   │   └── configAudio.py
│   ├── conectarIa/
│   ├── funcoes/
│   │   ├── email.py
│   │   ├── legenda.py
│   │   ├── pdf.py
│   │   ├── salvarAula.py
│   │   └── salvar_resumo.py
│   ├── processamento/
│   ├── reconhecimento/
│   │   └── vosk.py
│   ├── security/
│   └── web/
│       ├── professor/
│       │   └── audio.js
│       ├── aluno/
│       ├── rotas.py
│       ├── servidor.py
│       └── websocket.py
├── iniciar.sh
├── teste.py
├── requirements.txt
└── README.md
```

Os modelos de reconhecimento são disponibilizados separadamente e
não devem ser adicionados ao versionamento.

O CRUD PHP é um projeto independente e não precisa ser instalado
na TV Box.

## Instalação e execução

### Pré-requisitos

- Linux ou Debian.
- Python 3.
- Git.
- Ambiente virtual Python.
- Modelo Vosk compatível.
- Microfone.
- Navegador com suporte à Web Audio API.
- Cloudflared para acesso externo opcional.
- Credenciais Gemini e SMTP.
- API de destinatários disponível para envio coletivo.

### Clonar o repositório

```bash
git clone https://github.com/tigas2909/TRABALHO_IHC_1.git
cd TRABALHO_IHC_1
```

### Instalar dependências

```bash
sudo apt update

sudo apt install -y \
    python3 \
    python3-venv \
    python3-pip \
    curl \
    unzip \
    libportaudio2
```

Criar o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar as dependências Python:

```bash
python -m pip install -r requirements.txt
```

### Instalar o modelo Vosk

Criar o diretório de modelos:

```bash
mkdir -p modelos
cd modelos
```

Baixar o modelo FalaBrasil:

```bash
curl -L --fail --retry 3 -C - -O \
https://alphacephei.com/vosk/models/vosk-model-pt-fb-v0.1.1-20220516_2113.zip
```

Verificar a integridade:

```bash
unzip -t vosk-model-pt-fb-v0.1.1-20220516_2113.zip
```

Extrair o modelo:

```bash
unzip vosk-model-pt-fb-v0.1.1-20220516_2113.zip
cd ..
```

O arquivo compactado possui aproximadamente 1,6 GB.
Reserve espaço adicional para a extração.

### Configurar o modelo

Em `robo/config/configAudio.py`, configure o caminho do modelo:

```python
MODELOS_VOSK = {
    "pt": DIRETORIO_MODELOS /
    "vosk-model-pt-fb-v0.1.1-20220516_2113"
}
```

Configure o português como idioma padrão conforme a estrutura
existente do arquivo.

### Configurar credenciais

Utilize o arquivo de configuração de exemplo do projeto e
configure as variáveis privadamente.

Exemplo sem credenciais reais:

```dotenv
GEMINI_API_KEY=sua_chave
GEMINI_MODEL=nome_do_modelo_disponivel
REMETENTE=seu_email@example.com
SENHA=sua_senha_de_aplicativo
```

Em `robo/config/config.py`, configure `URL_API_EMAILS` com a URL
do endpoint PHP protegido.

Confira os nomes esperados pela versão atual do carregador
de configuração.

Nunca publique credenciais, senhas ou tokens.

### Inicialização automatizada

```bash
chmod +x iniciar.sh
bash iniciar.sh
```

O script de inicialização é responsável por iniciar os serviços
configurados e disponibilizar os endereços de acesso.

Na configuração testada com Cloudflare Tunnel, são apresentados
os endereços das interfaces:

```text
Aluno:     https://<endereco-do-tunel>/aluno/
Professor: https://<endereco-do-tunel>/professor/
```

O endereço fornecido pelo Quick Tunnel é temporário e pode mudar
após cada reinicialização.

### Execução manual

```bash
source .venv/bin/activate

python -m uvicorn robo.web.servidor:app \
    --host 0.0.0.0 \
    --port 8000
```

Interfaces disponíveis:

```text
/professor/
/aluno/
```

O modo local utiliza HTTP. Navegadores podem bloquear o acesso
ao microfone em endereços HTTP que não sejam considerados
contextos seguros.

### Acesso externo

Com `cloudflared` instalado, execute em outro terminal:

```bash
cloudflared tunnel --url http://127.0.0.1:8000
```

Utilize o endereço HTTPS informado pelo Cloudflare.

Mantenha os processos ativos durante a utilização e encerre
o túnel após os testes.

Não exponha controles de aula, documentos ou informações pessoais
sem autenticação e autorização adequadas.

### Modelos alternativos

| Idioma | Modelo de referência |
|---|---|
| Português | `vosk-model-pt-fb-v0.1.1-20220516_2113` |
| Português — leve | `vosk-model-small-pt-0.3` |
| Inglês — leve | `vosk-model-small-en-us-0.15` |
| Espanhol — leve | `vosk-model-small-es-0.42` |

[Catálogo oficial de modelos Vosk](https://alphacephei.com/vosk/models)

A versão atual utiliza exclusivamente o português como
configuração principal.

A expansão para outros idiomas depende de testes adicionais
e configuração dos modelos correspondentes.

A seleção de idioma não implica detecção automática da língua.

## API e comunicação web

| Método | Caminho | Finalidade |
|---|---|---|
| GET | `/api/status` | Verificar disponibilidade |
| GET | `/api/aula/status` | Consultar estado da aula |
| POST | `/api/aula/iniciar` | Criar sessão |
| POST | `/api/aula/audio` | Receber áudio PCM binário |
| POST | `/api/aula/legenda` | Registrar legenda manual |
| POST | `/api/aula/modo` | Alterar modo |
| POST | `/api/aula/finalizar` | Encerrar sessão |
| WebSocket | `/ws` | Distribuir estado e legendas |

Interfaces:

```text
/professor/
/aluno/
```

O frontend utiliza caminhos relativos e seleciona `ws` ou `wss`
conforme o protocolo da página.

Exemplo de evento parcial:

```json
{
    "tipo": "parcial",
    "texto": "Hoje vamos estudar"
}
```

## Gerenciamento de destinatários

O serviço PHP/MySQL hospedado no HOKAS oferece:

- Cadastro de destinatários.
- Listagem.
- Edição.
- Ativação e desativação.
- Exclusão.
- Consulta de endereços ativos pela API.

A aplicação utiliza uma camada `EmailRepository` com PDO e
prepared statements, uma camada `EmailController` e páginas
administrativas em `view/`.

Estrutura da tabela:

```sql
CREATE TABLE emails (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(254) NOT NULL UNIQUE,
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);
```

Exemplo de resposta da API:

```json
[
    "aluno@example.com"
]
```

A URL real do serviço deve ser configurada privadamente.

A autenticação da API, a proteção do painel administrativo e
a proteção CSRF são requisitos antes da utilização com
destinatários reais.

## Testes

### Disponibilidade do servidor

```bash
curl -f http://127.0.0.1:8000/api/status
```

### Interface textual

```bash
python -m robo.base
```

### Integração de documentos e e-mail

```bash
python -m teste
```

Utilize exclusivamente destinatários de teste.

### Benchmark isolado do Vosk

O seguinte teste permite avaliar o reconhecimento independentemente
do servidor web, do Cloudflare e da transmissão pelo navegador.

Utilize um arquivo `teste.wav` em formato PCM mono de 16 bits,
preferencialmente a 16 kHz.

```python
import wave
import time
import json
import resource

from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1)

inicio = time.perf_counter()

modelo = Model(
    "modelos/vosk-model-pt-fb-v0.1.1-20220516_2113"
)

carregamento = time.perf_counter() - inicio

textos = []

with wave.open("teste.wav", "rb") as audio:

    duracao = audio.getnframes() / audio.getframerate()

    rec = KaldiRecognizer(
        modelo,
        audio.getframerate()
    )

    inicio = time.perf_counter()

    while True:

        dados = audio.readframes(4000)

        if not dados:
            break

        if rec.AcceptWaveform(dados):

            resultado = json.loads(rec.Result())

            textos.append(
                resultado.get("text", "")
            )

    resultado = json.loads(rec.FinalResult())

    textos.append(
        resultado.get("text", "")
    )

    tempo = time.perf_counter() - inicio

memoria = (
    resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    / 1024
)

print("===== RESULTADO VOSK =====")
print("Transcrição:", " ".join(filter(None, textos)))
print(f"Duração: {duracao:.2f} s")
print(f"Carregamento: {carregamento:.2f} s")
print(f"Reconhecimento: {tempo:.2f} s")
print(f"Tempo total: {tempo + carregamento:.2f} s")
print(f"RTF: {tempo / duracao:.3f}")
print(f"Velocidade: {duracao / tempo:.2f}x")
print(f"Pico de RAM: {memoria:.2f} MiB")
```

A medição de memória apresentada utiliza a unidade retornada
pelo Linux.

### Validação do fluxo web

1. Iniciar o servidor.
2. Acessar a interface do professor.
3. Acessar a interface do aluno em outro navegador ou dispositivo.
4. Iniciar uma aula.
5. Autorizar o microfone.
6. Verificar as legendas parciais e definitivas.
7. Testar os modos de aula.
8. Finalizar a sessão.
9. Verificar a transcrição e os documentos gerados.
10. Confirmar o recebimento do PDF pelos destinatários de teste.

### Monitoramento de recursos

Durante os testes, é possível acompanhar o consumo de recursos
do dispositivo:

```bash
htop
```

```bash
free -h
```

```bash
df -h
```

O monitoramento durante sessões prolongadas é recomendado para
identificar crescimento de memória, sobrecarga de CPU e acúmulo
de blocos de áudio.

## Armazenamento e privacidade

As transcrições em JSON e os documentos TXT/PDF são preservados
localmente.

O progresso da aula utiliza escrita em arquivo temporário seguida
da substituição do arquivo definitivo, reduzindo o risco de
gravações incompletas.

Caso a geração do resumo ou o envio de e-mail falhe, os registros
previamente salvos podem ser recuperados.

O reenvio automático permanece planejado.

A captura de falas, nomes e e-mails exige cuidados relacionados
à privacidade e à Lei Geral de Proteção de Dados (LGPD).

Devem ser consideradas:

- Autorização para captura e processamento das aulas.
- Transparência sobre o processamento externo pelo Gemini.
- Controle de acesso às interfaces.
- Proteção dos documentos gerados.
- Limitação da retenção de dados.
- Proteção das credenciais.
- Utilização dos dados exclusivamente para a finalidade prevista.

O reconhecimento Vosk funciona localmente, mas o sistema
completo não é integralmente offline.

### Exclusões do versionamento

```gitignore
.env
.env.*
!.example.env
!.exemple.env
!.env.example

.venv/
.venv-tvbox/

__pycache__/
*.pyc

*.key
*.pem
chave_web.txt
cloudflare.log

modelos/
robo/modelos/

arquivos/emails/
arquivos/transcricoes/
arquivos/resumo/
arquivos/resumo_pdf/
```

O `.gitignore` não remove arquivos previamente rastreados nem
credenciais presentes no histórico do Git.

Qualquer segredo exposto deve ser revogado e substituído.

Não publique transcrições, documentos de aulas reais ou listas
de destinatários.

## Limitações

Apesar dos resultados obtidos, o projeto ainda apresenta limitações:

- A precisão do reconhecimento varia conforme a qualidade do
  áudio, pronúncia, ruído ambiente e vocabulário.
- Termos técnicos podem ser reconhecidos incorretamente.
- O hardware possui capacidade computacional limitada.
- A latência ponta a ponta ainda precisa ser medida.
- A estabilidade durante aulas completas necessita de validação.
- O resumo por IA depende de conexão com a internet.
- O envio de documentos depende da disponibilidade dos serviços
  externos.
- O endereço do Cloudflare Quick Tunnel é temporário.
- A proteção dos acessos externos ainda precisa ser consolidada.
- O desempenho multilíngue ainda não foi validado.

A ferramenta deve ser utilizada como recurso complementar de
acessibilidade, considerando as necessidades individuais dos
estudantes.

## Roadmap

### Concluído

- [x] Comandos textuais e modos de aula.
- [x] Transcrição estruturada em JSON.
- [x] Integração com Google Gemini.
- [x] Geração de documentos TXT/PDF.
- [x] Captura de áudio pelo navegador.
- [x] Integração Vosk e FastAPI.
- [x] Distribuição de legendas por WebSocket.
- [x] Interface funcional do professor.
- [x] Interface funcional do aluno.
- [x] CRUD remoto PHP/MySQL.
- [x] Integração SMTP.
- [x] Script de inicialização.
- [x] Execução em TV Box ARM64.
- [x] Acesso externo via Cloudflare Tunnel.
- [x] Benchmark comparativo entre Vosk e Whisper.
- [x] Substituição do modelo Vosk Small pelo FalaBrasil.
- [x] Otimização dos parâmetros de transmissão de áudio.

### Melhorias futuras

- [ ] Melhorar a precisão do reconhecimento.
- [ ] Avaliar técnicas de tratamento de ruído.
- [ ] Implementar correção contextual assíncrona com IA.
- [ ] Medir a latência ponta a ponta.
- [ ] Realizar benchmarks com diferentes vozes e ambientes.
- [ ] Validar estabilidade durante aulas completas.
- [ ] Expandir o suporte a outros idiomas.
- [ ] Consolidar autenticação e autorização.
- [ ] Proteger API, WebSocket, painel e documentos.
- [ ] Implementar recuperação e reenvio automático.
- [ ] Realizar avaliações de acessibilidade com usuários.
- [ ] Aprimorar a documentação técnica e de instalação.

## Contexto acadêmico e autores

| Informação | Descrição |
|---|---|
| Instituição | Instituto Federal do Paraná (IFPR) |
| Curso | Análise e Desenvolvimento de Sistemas (ADS) |
| Disciplina | Interação Humano-Computador (IHC) |
| Área | Acessibilidade e tecnologia educacional |
| Desenvolvedores | Tiago Siqueira e Breno |

**GitHub:** [tigas2909](https://github.com/tigas2909)

**Repositório:** [TRABALHO_IHC_1](https://github.com/tigas2909/TRABALHO_IHC_1)

---

<div align="center">

**A tecnologia deve ampliar o acesso ao conhecimento.**

Desenvolvido com foco em acessibilidade, inclusão e aproveitamento
de hardware de baixo custo.

</div>
