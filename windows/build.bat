
@echo off
echo Building Blink Reminder for Windows...

cd /d "%~dp0.."

python -m PyInstaller --noconfirm --clean --onefile --windowed --name BlinkReminder main.py

if errorlevel 1 (
    echo.
    echo BUILD FAILED!
    pause
    exit /b 1
)

echo.
echo Build completed successfully!
echo EXE location: dist\BlinkReminder.exe
pause
