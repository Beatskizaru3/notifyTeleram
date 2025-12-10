@echo off
REM Trade Notifier Bot - Windows Setup

echo ==================================================
echo Trade Notifier Bot - Windows Setup
echo ==================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo * %PYTHON_VERSION% found
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv_windows

REM Activate virtual environment
echo Activating virtual environment...
call venv_windows\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip wheel setuptools

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ==================================================
echo * Setup completed successfully!
echo ==================================================
echo.
echo To activate the virtual environment, run:
echo   venv_windows\Scripts\activate.bat
echo.
echo Then configure .env file with your Telegram credentials
echo and run the bot with:
echo   python -m src.main
echo.
pause
