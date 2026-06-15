CREATE DATABASE IF NOT EXISTS landingpage_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'landingpage_user'@'localhost'
  IDENTIFIED BY 'change_this_password';

GRANT ALL PRIVILEGES ON landingpage_db.* TO 'landingpage_user'@'localhost';

FLUSH PRIVILEGES;
