<?php
ini_set('display_errors', '1');
ini_set('display_startup_errors', '1');
error_reporting(E_ALL);
require_once __DIR__ . '/../scr/controller/EmailController.php';

$controller = new EmailController();

$mensagem = "";
$tipo = "";

$id = filter_input(
    $_SERVER['REQUEST_METHOD'] === 'POST' ? INPUT_POST : INPUT_GET,
    'id',
    FILTER_VALIDATE_INT
);

if (!$id || $id < 1) {
    header('Location: lista.php');
    exit;
}

$registro = $controller->SelectById($id);

if ($registro === null) {
    header('Location: listar.php');
    exit;
}

$email = $registro['email'];
$ativo = (bool) $registro['ativo'];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $email = trim($_POST['email'] ?? '');
    $status = $_POST['ativo'] ?? '';

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {

        $mensagem = "E-mail inválido.";
        $tipo = "erro";

    } elseif (!in_array($status, ['0', '1'], true)) {

        $mensagem = "Status inválido.";
        $tipo = "erro";

    } else {

        $ativo = $status === '1';

        if ($controller->Update($id, $email, $ativo)) {

            $mensagem = "E-mail atualizado com sucesso!";
            $tipo = "sucesso";

        } else {

            $mensagem = "Não foi possível atualizar o e-mail.";
            $tipo = "erro";
        }
    }
}

?>

<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Atualizar e-mail</title>

    <link rel="stylesheet" href="style.css">
</head>

<body>

    <header>
        <h1>Atualizar e-mail</h1>

        <nav>
            <a href="lista.php">Listar e-mails</a>
            <a href="inserir.php">Cadastrar e-mail</a>
        </nav>
    </header>

    <main class="pagina-form">

        <section class="card">

            <h2>Editar cadastro #<?= (int) $id ?></h2>

            <?php if ($mensagem !== ""): ?>

                <div class="mensagem <?= $tipo ?>">
                    <?= htmlspecialchars(
                        $mensagem,
                        ENT_QUOTES,
                        'UTF-8'
                    ) ?>
                </div>

            <?php endif; ?>

            <form method="POST" id="form-atualizar">

                <input
                    type="hidden"
                    name="id"
                    value="<?= (int) $id ?>"
                >

                <label for="email">E-mail</label>

                <input
                    type="email"
                    id="email"
                    name="email"
                    value="<?= htmlspecialchars(
                        $email,
                        ENT_QUOTES,
                        'UTF-8'
                    ) ?>"
                    maxlength="254"
                    required
                >

                <label for="ativo">Status</label>

                <select id="ativo" name="ativo">

                    <option value="1"
                        <?= $ativo ? 'selected' : '' ?>>
                        Ativo
                    </option>

                    <option value="0"
                        <?= !$ativo ? 'selected' : '' ?>>
                        Inativo
                    </option>

                </select>

                <button type="submit" class="btn-primary">
                    Atualizar
                </button>

                <a href="listar.php" class="btn-secondary">
                    Voltar
                </a>

            </form>

        </section>

    </main>

</body>

</html>