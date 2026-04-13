@echo off
REM Build SimpleTodo into a single Windows executable using PyInstaller.
REM Run this script from the project root on a Windows machine.

pip install -r requirements.txt

pyinstaller --onefile --windowed --name SimpleTodo main.py

echo.
echo Build complete. The executable is located in the "dist" folder.
pause
