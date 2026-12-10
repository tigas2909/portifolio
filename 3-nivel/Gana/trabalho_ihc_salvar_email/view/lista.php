<?php
ini_set('display_errors', '1');
ini_set('display_startup_errors', '1');
error_reporting(E_ALL);

require_once __DIR__ . '/../scr/controller/EmailController.php';

$controller = new EmailController();

// Tratamento das ações
if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $acao = $_POST['acao'] ?? '';
    $id = filter_input(INPUT_POST, 'id', FILTER_VALIDATE_INT);

    if ($id && $id > 0) {

        switch ($acao) {

            case 'excluir':
                $controller->DeleteById($id);
                break;

            case 'desativar':
            case 'ativar':

                $email = $controller->SelectById($id);

                if ($email !== null) {
                    $controller->Update(
                        $id,
                        $email['email'],
                        $acao === 'ativar'
                    );
                }

                break;
        }
    }

    header('Location: lista.php');
    exit;
}

// Listagem e filtro
$filtro = $_GET['filtro'] ?? '1';

$emails = $controller->listar();

if ($filtro === '2') {
    $emails = array_filter(
        $emails,
        fn($email) => (bool) $email['ativo']
    );
}

?>

<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>E-mails cadastrados</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header>
        <h1>Gerenciamento de e-mails</h1>

        <nav>
            <a href="inserir.php">Cadastrar e-mail</a>
        </nav>
    </header>

    <main class="pagina-lista">

        <section class="card lista">

            <h2>E-mails cadastrados</h2>

            <form method="GET">

                <label for="filtro">Filtrar e-mails</label>

                <select name="filtro" id="filtro">

                    <option value="1"
                        <?= $filtro === '1' ? 'selected' : '' ?>>
                        Todos
                    </option>

                    <option value="2"
                        <?= $filtro === '2' ? 'selected' : '' ?>>
                        Ativos
                    </option>

                </select>

                <button type="submit" class="btn-primary">
                    Filtrar
                </button>

            </form>

            <div class="table-container">

                <table>

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>E-mail</th>
                            <th>Status</th>
                            <th>Ações</th>
                        </tr>
                    </thead>

                    <tbody id="lista-emails">

                        <?php foreach ($emails as $email): ?>

                            <tr>

                                <td><?= (int) $email['id'] ?></td>

                                <td>
                                    <?= htmlspecialchars(
                                        $email['email'],
                                        ENT_QUOTES,
                                        'UTF-8'
                                    ) ?>
                                </td>

                                <td>
                                    <span class="status <?= $email['ativo'] ? 'ativo' : 'inativo' ?>">

                                        <?= $email['ativo'] ? 'Ativo' : 'Inativo' ?>

                                    </span>
                                </td>

                                <td class="acoes">

                                    <!-- Editar -->

                                    <a
                                        href="atualizar.php?id=<?= (int) $email['id'] ?>"
                                        class="btn btn-primary"
                                    >
                                        Editar
                                    </a>

                                    <!-- Ativar ou desativar -->

                                    <form method="POST">

                                        <input
                                            type="hidden"
                                            name="id"
                                            value="<?= (int) $email['id'] ?>"
                                        >

                                        <input
                                            type="hidden"
                                            name="acao"
                                            value="<?= $email['ativo'] ? 'desativar' : 'ativar' ?>"
                                        >

                                        <button
                                            type="submit"
                                            class="<?= $email['ativo'] ? 'btn-warning' : 'btn-success' ?>"
                                        >
                                            <?= $email['ativo'] ? 'Desativar' : 'Ativar' ?>
                                        </button>

                                    </form>

                                    <!-- Excluir -->

                                    <form method="POST">

                                        <input
                                            type="hidden"
                                            name="id"
                                            value="<?= (int) $email['id'] ?>"
                                        >

                                        <input
                                            type="hidden"
                                            name="acao"
                                            value="excluir"
                                        >

                                        <button
                                            type="submit"
                                            class="btn-danger"
                                        >
                                            Excluir
                                        </button>

                                    </form>

                                </td>

                            </tr>

                        <?php endforeach; ?>

                        <?php if (empty($emails)): ?>

                            <tr>
                                <td colspan="4">
                                    Nenhum e-mail encontrado.
                                </td>
                            </tr>

                        <?php endif; ?>

                    </tbody>

                </table>

            </div>

        </section>

    </main>

</body>
</html>