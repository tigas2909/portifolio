<?php

class EmailRepository {

    private PDO $pdo;

    public function __construct(PDO $pdo) {
        $this->pdo = $pdo;
    }

    public function listar(): array {
        $sql = "SELECT * FROM emails";
        return $this->pdo->query($sql)->fetchAll(PDO::FETCH_ASSOC);
    }

    public function listarAtivos(): array {
        $sql = "SELECT email FROM emails WHERE ativo = TRUE";
        return $this->pdo->query($sql)->fetchAll(PDO::FETCH_COLUMN);
    }

    public function buscarPorId(int $id): ?array {
        $sql = "SELECT * FROM emails WHERE id = :id";

        $stmt = $this->pdo->prepare($sql);
        $stmt->execute(["id" => $id]);

        return $stmt->fetch(PDO::FETCH_ASSOC) ?: null;
    }

    public function cadastrar(string $email): bool {
        $sql = "INSERT INTO emails (email) VALUES (:email)";

        $stmt = $this->pdo->prepare($sql);

        return $stmt->execute(["email" => $email]);
    }

    public function atualizar(int $id, string $email, bool $ativo): bool {
        $sql = "UPDATE emails
                SET email = :email, ativo = :ativo
                WHERE id = :id";

        $stmt = $this->pdo->prepare($sql);

        return $stmt->execute([
            "id" => $id,
            "email" => $email,
            "ativo" => (int) $ativo
        ]);
    }

    public function excluir(int $id): bool {
        $sql = "DELETE FROM emails WHERE id = :id";

        $stmt = $this->pdo->prepare($sql);

        return $stmt->execute(["id" => $id]);
    }
}