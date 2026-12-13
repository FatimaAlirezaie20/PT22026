<?php
require "db.php";

$action = $_POST["action"] ?? "";

if ($action === "add") {
    $stmt = $conn->prepare("INSERT INTO students (name, email, major) VALUES (?, ?, ?)");
    $stmt->bind_param("sss", $_POST["name"], $_POST["email"], $_POST["major"]);
    $stmt->execute();
    header("Location: index.php");
    exit;
}

if ($action === "update") {
    $stmt = $conn->prepare("UPDATE students SET name=?, email=?, major=? WHERE id=?");
    $stmt->bind_param("sssi", $_POST["name"], $_POST["email"], $_POST["major"], $_POST["id"]);
    $stmt->execute();
    header("Location: index.php");
    exit;
}

if ($action === "delete") {
    $stmt = $conn->prepare("DELETE FROM students WHERE id=?");
    $stmt->bind_param("i", $_POST["id"]);
    $stmt->execute();
    header("Location: index.php");
    exit;
}

$edit = null;
if (isset($_GET["edit"])) {
    $stmt = $conn->prepare("SELECT * FROM students WHERE id=?");
    $stmt->bind_param("i", $_GET["edit"]);
    $stmt->execute();
    $edit = $stmt->get_result()->fetch_assoc();
}

$students = $conn->query("SELECT * FROM students ORDER BY id DESC");
function h($v) { return htmlspecialchars($v, ENT_QUOTES, "UTF-8"); }
?>
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Student Management System</title>
  <style>
    body { font-family: Arial; max-width: 800px; margin: 30px auto; }
    input { padding: 7px; margin: 3px; }
    button { padding: 7px 12px; cursor: pointer; }
    table { width: 100%; border-collapse: collapse; margin-top: 20px; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
    th { background: #f0f0f0; }
    form.inline { display: inline; }
  </style>
</head>
<body>
  <h2>Student Management System</h2>

  <form method="post">
    <input type="hidden" name="action" value="<?= $edit ? 'update' : 'add' ?>">
    <?php if ($edit): ?><input type="hidden" name="id" value="<?= (int)$edit['id'] ?>"><?php endif; ?>
    <input name="name" placeholder="Name" required value="<?= $edit ? h($edit['name']) : '' ?>">
    <input name="email" type="email" placeholder="Email" required value="<?= $edit ? h($edit['email']) : '' ?>">
    <input name="major" placeholder="Major" required value="<?= $edit ? h($edit['major']) : '' ?>">
    <button type="submit"><?= $edit ? 'Update Student' : 'Add Student' ?></button>
    <?php if ($edit): ?><a href="index.php">Cancel</a><?php endif; ?>
  </form>

  <table>
    <tr><th>ID</th><th>Name</th><th>Email</th><th>Major</th><th>Actions</th></tr>
    <?php while ($s = $students->fetch_assoc()): ?>
    <tr>
      <td><?= (int)$s["id"] ?></td>
      <td><?= h($s["name"]) ?></td>
      <td><?= h($s["email"]) ?></td>
      <td><?= h($s["major"]) ?></td>
      <td>
        <a href="index.php?edit=<?= (int)$s['id'] ?>">Edit</a>
        <form class="inline" method="post" onsubmit="return confirm('Delete this student?')">
          <input type="hidden" name="action" value="delete">
          <input type="hidden" name="id" value="<?= (int)$s['id'] ?>">
          <button type="submit">Delete</button>
        </form>
      </td>
    </tr>
    <?php endwhile; ?>
  </table>
</body>
</html>