@echo off
echo Starting Application...
python auto_installer.py
IF %ERRORLEVEL% NEQ 0 (
    echo Error occurred during installation
    echo Please check the instructions above for manual steps
    pause
    exit /b 1
)
python main.py
pause