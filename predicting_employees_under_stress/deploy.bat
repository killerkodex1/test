@echo off
REM Windows Batch Script for Heroku Deployment
REM This script will guide you through deploying StressPredictor to Heroku

setlocal enabledelayedexpansion
cls

echo.
echo ========================================
echo  StressPredictor Heroku Deployment Tool
echo ========================================
echo.

REM Check if Heroku CLI is installed
heroku --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Heroku CLI is not installed!
    echo.
    echo Please install Heroku CLI from:
    echo https://devcenter.heroku.com/articles/heroku-cli
    echo.
    pause
    exit /b 1
)

echo [OK] Heroku CLI found
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed!
    pause
    exit /b 1
)

echo [OK] Git found
echo.

REM Display menu
:menu
echo.
echo Select an action:
echo.
echo 1. Login to Heroku
echo 2. Create new Heroku app
echo 3. Configure environment variables
echo 4. Add PostgreSQL database
echo 5. Deploy to Heroku
echo 6. Run migrations
echo 7. Train ML model
echo 8. View app logs
echo 9. Open app in browser
echo 0. Exit
echo.
set /p choice="Enter your choice (0-9): "

if "%choice%"=="1" goto login
if "%choice%"=="2" goto create
if "%choice%"=="3" goto config
if "%choice%"=="4" goto database
if "%choice%"=="5" goto deploy
if "%choice%"=="6" goto migrate
if "%choice%"=="7" goto train
if "%choice%"=="8" goto logs
if "%choice%"=="9" goto open
if "%choice%"=="0" goto end
echo Invalid choice! Please try again.
goto menu

:login
echo.
echo Logging in to Heroku...
echo.
heroku login
pause
goto menu

:create
echo.
set /p appname="Enter app name (or press Enter for auto-generated): "
if "%appname%"=="" (
    heroku create
) else (
    heroku create %appname%
)
echo.
echo [INFO] App created successfully!
echo.
pause
goto menu

:config
echo.
echo Configuring environment variables...
echo.
echo You need to set SECRET_KEY and DEBUG.
echo.
echo To generate a SECRET_KEY, run this in Python:
echo python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
echo.
set /p secret="Enter SECRET_KEY: "
set /p appname="Enter app name: "
echo.
heroku config:set SECRET_KEY="%secret%" -a %appname%
heroku config:set DEBUG="False" -a %appname%
heroku config:set ALLOWED_HOSTS="%appname%.herokuapp.com" -a %appname%
echo.
echo [OK] Environment variables configured!
echo.
pause
goto menu

:database
echo.
set /p appname="Enter app name: "
echo.
echo Adding PostgreSQL database...
echo.
echo Options:
echo - hobby-dev: Free (10,000 rows limit)
echo - standard-0: $50/month
echo.
set /p plan="Enter plan (default: hobby-dev): "
if "%plan%"=="" set plan=hobby-dev
echo.
heroku addons:create heroku-postgresql:%plan% -a %appname%
echo.
echo [OK] Database added!
echo.
pause
goto menu

:deploy
echo.
set /p appname="Enter app name: "
echo.
echo Setting up git remote...
heroku git:remote -a %appname%
echo.
echo Deploying to Heroku...
git push heroku main
echo.
if errorlevel 1 (
    echo [INFO] If main branch doesn't exist, trying master...
    git push heroku master
)
echo.
echo [OK] Deployment complete!
echo.
pause
goto menu

:migrate
echo.
set /p appname="Enter app name: "
echo.
echo Running database migrations...
heroku run python manage.py migrate -a %appname%
echo.
echo [OK] Migrations complete!
echo.
pause
goto menu

:train
echo.
set /p appname="Enter app name: "
echo.
echo Training ML model...
echo.
echo This may take a few minutes...
heroku run python train_xgboost_model.py -a %appname%
echo.
echo [OK] Model training complete!
echo.
pause
goto menu

:logs
echo.
set /p appname="Enter app name: "
echo.
echo Fetching recent logs (press Ctrl+C to stop)...
echo.
heroku logs -t -a %appname%
goto menu

:open
echo.
set /p appname="Enter app name: "
echo.
echo Opening app in browser...
heroku open -a %appname%
echo.
pause
goto menu

:end
echo.
echo Thank you for using StressPredictor Heroku Deployment Tool!
echo.
pause
