<?php
ini_set('display_errors', '1');
ini_set('display_startup_errors', '1');
error_reporting(E_ALL);

require_once __DIR__ . '/scr/controller/EmailController.php';

header('Content-Type: application/json; charset=utf-8');

$method = $_SERVER['REQUEST_METHOD'];

if ($method === 'GET') {
    $controller = new EmailController();

    echo json_encode($controller->SelectAtivos());
} else {
    http_response_code(405);
    header('Allow: GET');

    echo json_encode([
        'erro' => 'Método não permitido'
    ]);
}