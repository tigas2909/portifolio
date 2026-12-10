<?php
ini_set('display_errors', '1');
ini_set('display_startup_errors', '1');
error_reporting(E_ALL);

require_once __DIR__ . '/../scr/controller/EmailController.php';

$controller = new EmailController();

$mensagem = "";
$tipo = "";
$email = "";

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $email = trim($_POST['email'] ?? '');

    if ($controller->Insert($email)) {

        $mensagem = "E-mail cadastrado com sucesso!";
        $tipo = "sucesso";
        $email = "";

    } else {

        $mensagem = "Não foi possível cadastrar o e-mail.";
        $tipo = "erro";
    }
}

?>

<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Cadastrar e-mail</title>

    <link rel="stylesheet" href="style.css">
</head>

<body>

    <header>
        <h1>Cadastrar e-mail</h1>

        <nav>
            <a href="lista.php">Listar e-mails</a>
        </nav>
    </header>

    <main class="pagina-form">

        <section class="card">

            <h2>Novo e-mail</h2>

            <?php if ($mensagem !== ""): ?>

                <div class="mensagem <?= $tipo ?>">
                    <?= htmlspecialchars($mensagem, ENT_QUOTES, 'UTF-8') ?>
                </div>

            <?php endif; ?>

            <form method="POST" id="form-cadastro">

                <label for="email">E-mail</label>

                <input
                    type="email"
                    id="email"
                    name="email"
                    placeholder="aluno@exemplo.com"
                    value="<?= htmlspecialchars($email, ENT_QUOTES, 'UTF-8') ?>"
                    maxlength="254"
                    required
                >

                <button type="submit" class="btn-primary">
                    Cadastrar
                </button>

                <a href="listar.php" class="btn-secondary">
                    Voltar
                </a>

            </form>

        </section>

    </main>

</body>
</html>