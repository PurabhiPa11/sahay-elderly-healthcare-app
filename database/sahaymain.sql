DROP DATABASE IF EXISTS care_connect;
CREATE DATABASE care_connect;
USE care_connect;

-- Users Table (Updated with Signup Info)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50), -- Can be NULL now if we use Email for login
    email VARCHAR(100) UNIQUE, -- New Login ID
    password VARCHAR(255) NOT NULL,
    role ENUM('guardian', 'old_person') NOT NULL,
    full_name VARCHAR(100), -- Added
    mobile VARCHAR(20),     -- Added
    linked_user_id INT      -- Links an Old Person to a Guardian
);

-- Medicines Table
CREATE TABLE medicines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    name VARCHAR(100) NOT NULL,
    dosage VARCHAR(50),
    time_of_day VARCHAR(20),
    is_taken BOOLEAN DEFAULT FALSE,
    last_taken_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Appointments Table
CREATE TABLE appointments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    hospital_name VARCHAR(100),
    doctor_name VARCHAR(100),
    appointment_date DATETIME,
    notes TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Emergency Logs
CREATE TABLE emergency_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    trigger_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('Pending', 'Resolved') DEFAULT 'Pending',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE wellbeing_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    status_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);