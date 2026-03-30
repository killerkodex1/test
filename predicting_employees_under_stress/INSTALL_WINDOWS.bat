@echo off
REM Employee Stress Prediction System - Windows Installation Script
REM This script automates the setup process

setlocal enabledelayedexpansion

echo ============================================
echo Employee Stress Prediction System
echo Installation Script for Windows
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Python found: 
python --version
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
python -m venv wesad_env
call wesad_env\Scripts\activate.bat
echo Virtual environment created and activated
echo.

REM Install dependencies
echo [3/5] Installing Python dependencies...
echo This may take a few minutes...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully
echo.

REM Django setup
echo [4/5] Running Django migrations...
python manage.py makemigrations
python manage.py migrate
echo Django migrations completed
echo.

REM Final instructions
echo [5/5] Setup Complete!
echo.
echo ============================================
echo NEXT STEPS:
echo ============================================
echo.
echo 1. DATABASE SETUP:
echo    - Open MySQL Workbench
echo    - Go to Server ^> Data Import
echo    - Select: Database\predicting_employees_under_stress.sql
echo    - Click Start Import
echo.
echo 2. CONFIGURE DATABASE PASSWORD:
echo    - Edit: predicting_employees_under_stress\settings.py
echo    - Find: 'PASSWORD': 'root',
echo    - Replace 'root' with your MySQL password
echo.
echo 3. START THE APPLICATION:
echo    - Open Command Prompt in this folder
echo    - Run: wesad_env\Scripts\activate.bat
echo    - Run: python manage.py runserver
echo.
echo 4. ACCESS THE APPLICATION:
echo    - Homepage: http://127.0.0.1:8000/
echo    - Admin: http://127.0.0.1:8000/serviceproviderlogin/
echo    - Admin Credentials: Admin / Admin
echo.
echo ============================================
echo.
pause
