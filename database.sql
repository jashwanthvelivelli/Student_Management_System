-- File Description: MySQL database schema, indexes, constraints, and default admin seed.
-- Project Name: Student Management System

CREATE DATABASE IF NOT EXISTS student_management_system
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE student_management_system;

CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_admin_username (username),
    INDEX idx_admin_email (email)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(30) NOT NULL UNIQUE,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    phone_number VARCHAR(20) NOT NULL,
    department VARCHAR(80) NOT NULL,
    academic_year VARCHAR(20) NOT NULL,
    section VARCHAR(10) NOT NULL,
    cgpa FLOAT NOT NULL,
    attendance_percentage FLOAT NOT NULL,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(20) NOT NULL,
    address TEXT NOT NULL,
    city VARCHAR(80) NOT NULL,
    state VARCHAR(80) NOT NULL,
    zip_code VARCHAR(12) NOT NULL,
    parent_name VARCHAR(120) NOT NULL,
    parent_contact VARCHAR(20) NOT NULL,
    admission_date DATE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Active',
    profile_image VARCHAR(255),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT chk_cgpa CHECK (cgpa >= 0 AND cgpa <= 10),
    CONSTRAINT chk_attendance CHECK (attendance_percentage >= 0 AND attendance_percentage <= 100),
    CONSTRAINT chk_status CHECK (status IN ('Active', 'Inactive')),
    INDEX idx_student_id (student_id),
    INDEX idx_student_email (email),
    INDEX idx_student_department (department),
    INDEX idx_student_year (academic_year),
    INDEX idx_student_status (status)
) ENGINE=InnoDB;

INSERT INTO admins (username, email, password_hash)
VALUES (
    'admin',
    'admin@example.com',
    'pbkdf2:sha256:1000000$smsdefault$c8d22f2c083e29f5312a19aa949a7f7c64b19e45f27cb4086f4411f65e9ec6b3'
)
ON DUPLICATE KEY UPDATE username = username;

INSERT INTO students (
    student_id, full_name, email, phone_number, department, academic_year, section,
    cgpa, attendance_percentage, date_of_birth, gender, address, city, state,
    zip_code, parent_name, parent_contact, admission_date, status
) VALUES
('CSE-2026-001', 'Aarav Sharma', 'aarav.sharma@example.com', '9876543210', 'Computer Science', 'Third Year', 'A', 8.72, 91.5, '2005-02-14', 'Male', '12 Lake View Road', 'Pune', 'Maharashtra', '411001', 'Rajesh Sharma', '9876501234', '2023-08-01', 'Active'),
('ECE-2026-002', 'Ananya Rao', 'ananya.rao@example.com', '9876543211', 'Electronics', 'Second Year', 'B', 8.95, 94.0, '2006-06-18', 'Female', '44 Garden Street', 'Bengaluru', 'Karnataka', '560001', 'Meera Rao', '9876501235', '2024-08-01', 'Active')
ON DUPLICATE KEY UPDATE student_id = student_id;
