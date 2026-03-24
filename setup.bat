@echo off
REM First-time setup script for Windows

echo.
echo ========================================
echo Sustainability Commerce System Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Python is installed: %python --version%
echo.

REM Create virtual environment
echo [2/4] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)
echo Virtual environment created/found.
echo.

REM Activate virtual environment
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo Virtual environment activated.
echo.

REM Install dependencies
echo [4/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully.
echo.

REM Check for .env file
if not exist .env (
    echo.
    echo IMPORTANT: Create .env file
    echo ========================================
    echo 1. Copy .env.example to .env
    echo    - Or run: copy .env.example .env
    echo.
    echo 2. Edit .env and add your OpenAI API key:
    echo    OPENAI_API_KEY=sk-your-key-here
    echo.
    echo 3. Get your API key from: https://platform.openai.com/account/api-keys
    echo.
    echo 4. Once configured, run: python app.py
    echo ========================================
    echo.
    pause
) else (
    echo .env file found. Proceeding...
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure you have created .env file with OpenAI API key
echo 2. Run: python test_setup.py (to verify installation)
echo 3. Run: python app.py (to start the application)
echo.
echo Application will be available at: http://localhost:5000
echo.
pause
