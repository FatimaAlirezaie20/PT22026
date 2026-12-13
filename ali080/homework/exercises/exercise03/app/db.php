<?php
mysqli_report(MYSQLI_REPORT_OFF);

$host = getenv('DB_HOST');
$name = getenv('DB_NAME');
$user = getenv('DB_USER');
$pass = getenv('DB_PASSWORD');

$conn = null;
for ($i = 0; $i < 30; $i++) {
    $conn = @new mysqli($host, $user, $pass, $name);
    if (!$conn->connect_errno) {
        break;
    }
    sleep(2);
}

if ($conn->connect_errno) {
    die("Database connection failed: " . $conn->connect_error);
}

$conn->query("CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    major VARCHAR(100) NOT NULL
)");