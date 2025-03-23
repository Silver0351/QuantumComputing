@echo off
echo Starting Tonal Compression Platform Installation...
echo Version 3.4.0 - March 23, 2025 (PETN Enhanced)
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo Python not found! Please install Python 3.11 or newer.
    echo Visit: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Run auto installer
echo Running system initialization...
python auto_installer.py

REM Check if installation was successful
if errorlevel 1 (
    echo Installation failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo Installation completed successfully!
echo Starting Tonal Compression Platform...

REM Start the application
python main.py

pause
