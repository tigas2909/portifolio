<?php 
    ini_set('display_errors', '1');
    ini_set('display_startup_errors', '1');
    error_reporting(E_ALL);
 ?>
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Painel Administrativo</title>

    <link rel="stylesheet" href="home.css">
</head>

<body>

    <header>
        <h1>Painel Administrativo</h1>
        <p>Sistema de acessibilidade educacional</p>
    </header>

    <main>

        <section class="introducao">
            <h2>Gerenciamento de destinatários</h2>

            <p>
                Gerencie os e-mails dos alunos que receberão
                os resumos das aulas automaticamente.
            </p>
        </section>

        <section class="menu">

            <a href="inserir.php" class="card">
                <span class="icone">+</span>

                <h2>Cadastrar e-mail</h2>

                <p>
                    Adicione um novo destinatário
                    para receber os resumos.
                </p>

                <span class="botao">Cadastrar</span>
            </a>

            <a href="listar.php" class="card">
                <span class="icone">≡</span>

                <h2>Gerenciar e-mails</h2>

                <p>
                    Consulte, atualize, ative,
                    desative ou exclua destinatários.
                </p>

                <span class="botao">Gerenciar</span>
            </a>

            <a href="../index.php" class="card">
                <span class="icone">&lt;/&gt;</span>

                <h2>API de e-mails</h2>

                <p>
                    Consulte o endpoint utilizado pelo
                    sistema de envio automático.
                </p>

                <span class="botao">Acessar API</span>
            </a>

        </section>

    </main>

    <footer>
        <p>Sistema de Acessibilidade Educacional — IHC</p>
    </footer>

</body>
</html>