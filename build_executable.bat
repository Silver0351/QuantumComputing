@echo off
echo Building Quantum Framework Benchmark Suite Executable...
echo.

echo Creating icon...
python create_icon.py

echo Building executable...
python build_standalone_executable.py

echo.
echo Build process completed.
echo The executable installer can be found in the dist directory.
echo.
pause