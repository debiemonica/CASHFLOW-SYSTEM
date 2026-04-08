<?php
session_start();

$host = 'postgres';
$db   = 'cashflow';
$user = 'cashflow_user';
$pass = 'cashflow_pass';

$conn = pg_connect("host=$host dbname=$db user=$user password=$pass");
?>

<!DOCTYPE html>
<html>
<head>
  <title>Cash Flow - Login</title>
  <style>
    body {
      background-color: #0d0d1a;
      color: #e0d9ff;
      font-family: 'Segoe UI', sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }
    .box {
      background: #1a1a2e;
      padding: 40px;
      border-radius: 12px;
      border: 1px solid #7F77DD;
      width: 320px;
    }
    h2 { color: #a78bfa; text-align: center; }
    input {
      width: 100%;
      padding: 10px;
      margin: 10px 0;
      background: #0d0d1a;
      border: 1px solid #7F77DD;
      border-radius: 6px;
      color: #e0d9ff;
    }
    button {
      width: 100%;
      padding: 10px;
      background: #7F77DD;
      color: white;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-size: 16px;
    }
    button:hover { background: #534AB7; }
  </style>
</head>
<body>
  <div class="box">
    <h2>💸 Cash Flow</h2>
    <form method="POST">
      <input type="text" name="username" placeholder="Username" required/>
      <input type="password" name="password" placeholder="Password" required/>
      <button type="submit">Login</button>
    </form>
  </div>
</body>
</html>