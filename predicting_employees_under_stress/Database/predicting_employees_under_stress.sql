-- MySQL Database Schema for Employee Stress Prediction System
-- Created: 2024
-- Description: Database schema for storing employee information and stress predictions

CREATE DATABASE IF NOT EXISTS predicting_employees_under_stress;
USE predicting_employees_under_stress;

-- Table: auth_user (Django default)
CREATE TABLE IF NOT EXISTS auth_user (
  id INT PRIMARY KEY AUTO_INCREMENT,
  password VARCHAR(128) NOT NULL,
  last_login DATETIME DEFAULT NULL,
  is_superuser BOOLEAN NOT NULL DEFAULT FALSE,
  username VARCHAR(150) NOT NULL UNIQUE,
  first_name VARCHAR(150) NOT NULL,
  last_name VARCHAR(150) NOT NULL,
  email VARCHAR(254) NOT NULL UNIQUE,
  is_staff BOOLEAN NOT NULL DEFAULT FALSE,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  date_joined DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table: Remote_User_Employee
CREATE TABLE IF NOT EXISTS Remote_User_employee (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT NOT NULL UNIQUE,
  employee_id VARCHAR(50) NOT NULL UNIQUE,
  age INT NOT NULL,
  gender VARCHAR(20) NOT NULL,
  education_level VARCHAR(50) NOT NULL,
  marital_status VARCHAR(50) NOT NULL,
  department VARCHAR(100) NOT NULL,
  region VARCHAR(100) NOT NULL,
  working_hours INT NOT NULL,
  flexible_timings BOOLEAN NOT NULL DEFAULT FALSE,
  workload_level VARCHAR(50) NOT NULL,
  performance_rating FLOAT NOT NULL,
  years_at_company INT NOT NULL,
  training_time INT NOT NULL,
  companies_worked INT NOT NULL,
  monthly_income INT NOT NULL,
  salary_hike_percentage FLOAT NOT NULL,
  work_satisfaction FLOAT NOT NULL,
  recruitment_channel VARCHAR(100) NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
  INDEX idx_employee_id (employee_id),
  INDEX idx_department (department),
  INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table: Remote_User_StressPrediction
CREATE TABLE IF NOT EXISTS Remote_User_stressprediction (
  id INT PRIMARY KEY AUTO_INCREMENT,
  employee_id INT NOT NULL,
  predicted_stress VARCHAR(50) NOT NULL,
  confidence_score FLOAT NOT NULL,
  naive_bayes_prediction VARCHAR(50) DEFAULT NULL,
  svm_prediction VARCHAR(50) DEFAULT NULL,
  logistic_regression_prediction VARCHAR(50) DEFAULT NULL,
  knn_prediction VARCHAR(50) DEFAULT NULL,
  decision_tree_prediction VARCHAR(50) DEFAULT NULL,
  sgd_prediction VARCHAR(50) DEFAULT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (employee_id) REFERENCES Remote_User_employee(id) ON DELETE CASCADE,
  INDEX idx_predicted_stress (predicted_stress),
  INDEX idx_created_at (created_at),
  INDEX idx_employee_id (employee_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table: Service_Provider_AdminUser
CREATE TABLE IF NOT EXISTS Service_Provider_adminuser (
  id INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(150) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  email VARCHAR(254) NOT NULL UNIQUE,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX idx_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table: Service_Provider_ModelPerformance
CREATE TABLE IF NOT EXISTS Service_Provider_modelperformance (
  id INT PRIMARY KEY AUTO_INCREMENT,
  model_name VARCHAR(100) NOT NULL,
  accuracy FLOAT NOT NULL,
  precision FLOAT NOT NULL,
  recall FLOAT NOT NULL,
  f1_score FLOAT NOT NULL,
  training_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  training_samples INT NOT NULL,
  INDEX idx_training_date (training_date),
  INDEX idx_model_name (model_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert default admin user
INSERT IGNORE INTO Service_Provider_adminuser (username, password, email) 
VALUES ('Admin', 'Admin', 'admin@employeestress.com');

-- Create Views for Analytics
CREATE OR REPLACE VIEW v_stress_summary AS
SELECT 
  predicted_stress,
  COUNT(*) as total_count,
  ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Remote_User_stressprediction), 2) as percentage
FROM Remote_User_stressprediction
GROUP BY predicted_stress;

-- Create View for Employee Statistics
CREATE OR REPLACE VIEW v_employee_statistics AS
SELECT 
  e.id,
  e.employee_id,
  e.department,
  e.region,
  COUNT(sp.id) as prediction_count,
  MAX(sp.created_at) as last_prediction,
  ROUND(AVG(sp.confidence_score), 3) as avg_confidence
FROM Remote_User_employee e
LEFT JOIN Remote_User_stressprediction sp ON e.id = sp.employee_id
GROUP BY e.id, e.employee_id, e.department, e.region;

-- Grant permissions to MySQL user
-- GRANT ALL PRIVILEGES ON predicting_employees_under_stress.* TO 'root'@'localhost' IDENTIFIED BY 'root';
-- FLUSH PRIVILEGES;
