import smtplib
from email.message import EmailMessage
from pathlib import Path

from ..config.config import (
    RESUMO_PDF,
    RESUMO,
    TRANSCRICOES,
    REMETENTE,
    SENHA,
    URL_API_EMAILS
)
import requests

caminho_resumo_pdf = RESUMO_PDF
caminho_resumo = RESUMO
caminho_transcricoes = TRANSCRICOES

def obter_emails():
    try:
        resposta = requests.get(URL_API_EMAILS, timeout=10)
        resposta.raise_for_status()

        emails = resposta.json()

        if not isinstance(emails, list):
            print("[ERRO] Resposta inválida da API.")
            return []

        return [
            email.strip()
            for email in emails
            if isinstance(email, str) and email.strip()
        ]

    except (requests.RequestException, ValueError) as erro:
        print(f"[ERRO] Falha ao consultar API de e-mails: {erro}")
        return []



def enviar_email(destinatario, arquivo, tipo_arquivo, assunto):
    try:
        remetente = REMETENTE
        senha = SENHA

        if not remetente or not senha:
            print("[ERRO] Credenciais de e-mail não configuradas.")
            return False

        caminho = Path(arquivo)

        if not caminho.is_file():
            print(f"[ERRO] Arquivo não encontrado: {caminho}")
            return False

        mensagem = EmailMessage()

        mensagem["From"] = remetente
        mensagem["To"] = destinatario
        mensagem["Subject"] = assunto

        mensagem.set_content("Segue o arquivo em anexo.")

        with caminho.open("rb") as documento:
            mensagem.add_attachment(
                documento.read(),
                maintype="application",
                subtype=tipo_arquivo,
                filename=caminho.name
            )

        print(f"[INFO] Enviando e-mail para: {destinatario}")

        with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as servidor:
            servidor.starttls()
            servidor.login(remetente, senha)
            servidor.send_message(mensagem)

        print(f"[OK] E-mail enviado para: {destinatario}")

        return True

    except FileNotFoundError as erro:
        print(f"[ERRO] Arquivo não encontrado: {erro}")
        return False

    except smtplib.SMTPAuthenticationError as erro:
        print(f"[ERRO] Falha na autenticação: {erro}")
        return False

    except smtplib.SMTPException as erro:
        print(f"[ERRO] Falha SMTP: {erro}")
        return False

    except Exception as erro:
        print(f"[ERRO] {type(erro).__name__}: {erro}")
        return False


def chamar_funcao(email, nome_arquivo, tipo_envio, assunto):

    # Enviar para todos os alunos
    if email is None:

        destinatarios = obter_emails()

        if not destinatarios:
            print("[ERRO] Nenhum destinatário disponível.")
            return False

        resultados = []

        for destinatario in destinatarios:

            resposta = enviar_email(
                destinatario,
                nome_arquivo,
                tipo_envio,
                assunto
            )

            resultados.append(resposta)

        enviados = resultados.count(True)
        total = len(resultados)

        print(f"[INFO] E-mails enviados: {enviados}/{total}")

        return all(resultados)

    # Enviar para um aluno específico
    return enviar_email(
        email,
        nome_arquivo,
        tipo_envio,
        assunto
    )

def enviar_resumo_pdf(nome_arquivo, data, email=None):

    arquivo = caminho_resumo_pdf / nome_arquivo

    if arquivo.is_file():

        return chamar_funcao(
            email,
            arquivo,
            "pdf",
            f"Resumo da aula {data}"
        )

    print(f"[ERRO] PDF não encontrado: {arquivo}")
    return False


def enviar_resumo(nome_arquivo, data, email=None):

    arquivo = caminho_resumo / nome_arquivo

    if arquivo.is_file():

        return chamar_funcao(
            email,
            arquivo,
            "octet-stream",
            f"Resumo da aula {data}"
        )

    print(f"[ERRO] Resumo não encontrado: {arquivo}")
    return False


def enviar_transcricao(nome_arquivo, data, email=None):

    arquivo = caminho_transcricoes / nome_arquivo

    if arquivo.is_file():

        return chamar_funcao(
            email,
            arquivo,
            "json",
            f"Transcrição da aula {data}"
        )

    print(f"[ERRO] Transcrição não encontrada: {arquivo}")
    return False