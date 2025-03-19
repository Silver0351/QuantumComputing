@echo off
echo Starting Tonal Compression System Setup...

REM Check for Python installation
python --version > nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Python not found. Please install Python 3.11 or newer.
    echo Visit: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Run auto installer
echo Installing required dependencies...
python auto_installer.py
IF %ERRORLEVEL% NEQ 0 (
    echo Error occurred during installation
    echo Please check the instructions above for manual steps
    pause
    exit /b 1
)

REM Launch main application
echo Starting application...
python main.py
pause