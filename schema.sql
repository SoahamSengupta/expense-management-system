CREATE DATABASE IF NOT EXISTS expense_management_system;

USE expense_management_system;

CREATE TABLE expenses (

    expense_id INT AUTO_INCREMENT PRIMARY KEY,

    amount DECIMAL(10,2) NOT NULL,

    category VARCHAR(50) NOT NULL,

    description VARCHAR(255),

    expense_date DATE NOT NULL

);