CREATE DATABASE IF NOT EXISTS student_management_system;
USE student_management_system;

CREATE TABLE IF NOT EXISTS admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

INSERT INTO admin (username, password) VALUES ('admin', 'password123')
ON DUPLICATE KEY UPDATE password='password123';

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    course VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
);

INSERT INTO students (student_id, name, age, course, email) VALUES 
('S101', 'Kasun', 22, 'Computer Science', 'kasun@gmail.com'),
('S102', 'Jeni', 23, 'Mathematics', 'jeni@gmail.com');