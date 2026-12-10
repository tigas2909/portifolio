<?php

require_once __DIR__ . '/../.config/conn.php';
require_once __DIR__ . '/../repository/EmailRepository.php';

class EmailController {

    private EmailRepository $EmailRepo;
    private PDO $conn;

    public function __construct() {
        $this->conn = Conn::conectar();
        $this->EmailRepo = new EmailRepository($this->conn);
    }

    // Cadastrar
    public function Insert(string $email): bool {
        try {
            return $this->EmailRepo->cadastrar($email);
        } catch (PDOException $e) {
            error_log($e->getMessage());
            return false;
        }
    }

    // Listar todos
    public function listar(): array {
        return $this->EmailRepo->listar();
    }

    // Listar ativos
    public function SelectAtivos(): array {
        return $this->EmailRepo->listarAtivos();
    }

    // Buscar por ID
    public function SelectById(int $id): ?array {
        return $this->EmailRepo->buscarPorId($id);
    }

    // Excluir
    public function DeleteById(int $id): bool {
        try {
            return $this->EmailRepo->excluir($id);
        } catch (PDOException $e) {
            error_log($e->getMessage());
            return false;
        }
    }

    // Atualizar
    public function Update(int $id, string $email, bool $ativo): bool {
        if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
            return false;
        }

        try {
            return $this->EmailRepo->atualizar($id, $email, $ativo);
        } catch (PDOException $e) {
            error_log($e->getMessage());
            return false;
        }
    }
}