from datetime import datetime

from robo.funcoes.email import obter_emails, chamar_funcao
from robo.funcoes.pdf import gerar_pdf


def testar():
    print("\n========== TESTE DO SISTEMA ==========\n")

    try:
        # 1. Testar API de e-mails
        print("[1/3] Consultando API de e-mails...")

        emails = obter_emails()

        if not emails:
            raise RuntimeError("Nenhum destinatário encontrado.")

        print(f"[OK] Destinatários encontrados: {len(emails)}")

        # 2. Testar geração de PDF
        print("\n[2/3] Gerando PDF...")

        resumo = """
# Aula de teste

## Programação orientada a objetos

Esta aula foi criada para testar a integração do sistema.

- Classes e objetos
- Encapsulamento
- Herança
- Polimorfismo

## Objetivo

Verificar a geração de PDF e o envio automático de e-mails.
"""

        data = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        caminho = gerar_pdf(resumo, f"teste_{data}")

        if not caminho.is_file():
            raise RuntimeError("PDF não foi gerado.")

        print(f"[OK] PDF gerado: {caminho}")

        # 3. Testar envio automático
        print("\n[3/3] Testando envio de e-mails...")

        confirmar = input(
            f"Enviar PDF para os {len(emails)} destinatários ativos? (s/n): "
        )

        if confirmar.lower().strip() != "s":
            print("[INFO] Envio cancelado.")
            return

        resultado = chamar_funcao(
            None,
            caminho,
            "pdf",
            "Teste de integração - IHC"
        )

        if not resultado:
            raise RuntimeError("Falha no envio de e-mails.")

        print("\n[OK] E-mails enviados!")
        print("\n========== TESTES CONCLUÍDOS ==========")

    except Exception as erro:
        print(f"\n[ERRO] {type(erro).__name__}: {erro}")


if __name__ == "__main__":
    testar()