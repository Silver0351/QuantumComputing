@echo off
REM LilyGo ESP32 S3 Benchmark Launcher for Windows 
REM This batch file helps users prepare benchmark files and set up their device
REM Version 3.4.0 - March 23, 2025 (PETN Enhanced)

echo.
echo === LilyGo ESP32 S3 Tonal Compression Benchmark System ===
echo Version 3.4.0 - Triple Hybrid Engine (PETN Enhanced)
echo.
echo This launcher will help you set up the tonal compression benchmark system.
echo.

set MENU_OPTION=0

:MENU
echo Please select an option:
echo.
echo 1. Generate benchmark test files
echo 2. Set up Arduino IDE for LilyGo ESP32 S3
echo 3. Open benchmark source code
echo 4. Read documentation
echo 5. Exit
echo.
set /p MENU_OPTION="Enter option (1-5): "

if "%MENU_OPTION%"=="1" goto GENERATE_FILES
if "%MENU_OPTION%"=="2" goto SETUP_ARDUINO
if "%MENU_OPTION%"=="3" goto OPEN_SOURCE
if "%MENU_OPTION%"=="4" goto READ_DOCS
if "%MENU_OPTION%"=="5" goto EXIT

echo.
echo Invalid option. Please try again.
goto MENU

:GENERATE_FILES
echo.
echo === Generating Benchmark Test Files ===
echo.

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Python not found. Please install Python to generate test files.
    echo You can download Python from https://www.python.org/downloads/
    echo.
    echo Press any key to return to the menu...
    pause >nul
    goto MENU
)

REM Check if the benchmark generator exists
if not exist "generate_benchmark_data.py" (
    echo Error: generate_benchmark_data.py not found in the current directory.
    echo Please make sure you are running this batch file from the correct location.
    echo.
    echo Press any key to return to the menu...
    pause >nul
    goto MENU
)

echo Generating benchmark test files using Python...
python generate_benchmark_data.py

if %ERRORLEVEL% NEQ 0 (
    echo Error occurred while generating benchmark files.
    echo.
    echo Press any key to return to the menu...
    pause >nul
    goto MENU
) else (
    echo Benchmark files generated successfully!
    echo.
    echo Remember to copy these files to the root directory of your SD card:
    echo - benchmark_data.bin
    echo - large_test.bin
    echo.
    echo Press any key to return to the menu...
    pause >nul
    goto MENU
)

:SETUP_ARDUINO
echo.
echo === Setting up Arduino IDE for LilyGo ESP32 S3 ===
echo.

echo This will open your web browser to download the necessary software.
echo.
echo Steps to follow:
echo 1. Download and install Arduino IDE if you haven't already
echo 2. Install ESP32 board support package
echo 3. Configure TFT_eSPI library
echo.
echo Would you like to continue?
choice /c YN /m "Press Y for Yes or N for No: "

if ERRORLEVEL 2 goto MENU
if ERRORLEVEL 1 (
    echo.
    echo Opening web browser to Arduino IDE download page...
    start https://www.arduino.cc/en/software
    
    echo.
    echo Opening ESP32 board support installation guide...
    if exist "ARDUINO_INSTALL.md" (
        start ARDUINO_INSTALL.md
    ) else (
        echo Error: ARDUINO_INSTALL.md not found.
    )
    
    echo.
    echo Press any key to return to the menu...
    pause >nul
    goto MENU
)

:OPEN_SOURCE
echo.
echo === Opening Benchmark Source Code ===
echo.

echo Which source file would you like to open?
echo.
echo 1. Benchmark Sketch (tonal_benchmark_fixed.ino)
echo 2. Complete Setup Sketch (LilyGo_Complete_Setup.ino)
echo 3. Hardware Tester Sketch (LilyGoTester.ino)
echo 4. Factory Reset Sketch (FactoryReset.ino)
echo 5. Return to main menu
echo.
set /p SOURCE_OPTION="Enter option (1-5): "

if "%SOURCE_OPTION%"=="1" (
    if exist "tonal_benchmark_fixed.ino" (
        start tonal_benchmark_fixed.ino
    ) else (
        echo Error: tonal_benchmark_fixed.ino not found.
    )
) else if "%SOURCE_OPTION%"=="2" (
    if exist "LilyGo_Complete_Setup.ino" (
        start LilyGo_Complete_Setup.ino
    ) else (
        echo Error: LilyGo_Complete_Setup.ino not found.
    )
) else if "%SOURCE_OPTION%"=="3" (
    if exist "LilyGoTester.ino" (
        start LilyGoTester.ino
    ) else (
        echo Error: LilyGoTester.ino not found.
    )
) else if "%SOURCE_OPTION%"=="4" (
    if exist "FactoryReset.ino" (
        start FactoryReset.ino
    ) else (
        echo Error: FactoryReset.ino not found.
    )
) else if "%SOURCE_OPTION%"=="5" (
    goto MENU
) else (
    echo Invalid option. Please try again.
)

echo.
echo Press any key to return to the menu...
pause >nul
goto MENU

:READ_DOCS
echo.
echo === Documentation ===
echo.

echo Which documentation would you like to read?
echo.
echo 1. Benchmark Guide (TONAL_BENCHMARK_README.md)
echo 2. Arduino Setup Guide (ARDUINO_INSTALL.md)
echo 3. Troubleshooting Guide (DIAGNOSTIC_README.md)
echo 4. Quantum Tonal Guide with PETN Enhancement (QUANTUM_TONAL_README.md)
echo 5. Return to main menu
echo.
set /p DOC_OPTION="Enter option (1-5): "

if "%DOC_OPTION%"=="1" (
    if exist "TONAL_BENCHMARK_README.md" (
        start TONAL_BENCHMARK_README.md
    ) else (
        echo Error: TONAL_BENCHMARK_README.md not found.
    )
) else if "%DOC_OPTION%"=="2" (
    if exist "ARDUINO_INSTALL.md" (
        start ARDUINO_INSTALL.md
    ) else (
        echo Error: ARDUINO_INSTALL.md not found.
    )
) else if "%DOC_OPTION%"=="3" (
    if exist "DIAGNOSTIC_README.md" (
        start DIAGNOSTIC_README.md
    ) else (
        echo Error: DIAGNOSTIC_README.md not found.
    )
) else if "%DOC_OPTION%"=="4" (
    if exist "QUANTUM_TONAL_README.md" (
        start QUANTUM_TONAL_README.md
    ) else (
        echo Error: QUANTUM_TONAL_README.md not found.
    )
) else if "%DOC_OPTION%"=="5" (
    goto MENU
) else (
    echo Invalid option. Please try again.
)

echo.
echo Press any key to return to the menu...
pause >nul
goto MENU

:EXIT
echo.
echo Thank you for using the LilyGo ESP32 S3 Tonal Compression Benchmark System.
echo Version 3.4.0 - Triple Hybrid Engine with PETN Enhancement
echo Goodbye!
echo.
exit /b
