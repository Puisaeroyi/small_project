@echo off
REM Simple build script without virtual environment
REM Use this if build_exe.bat fails with venv errors

echo ===============================================
echo   Shift Handover - Simple Build Script
echo ===============================================
echo.
echo This script installs dependencies globally
echo (No virtual environment)
echo.

REM Check Python installation
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found in PATH
    echo Install Python 3.11+ from https://www.python.org/
    pause
    exit /b 1
)
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo Installing dependencies globally...
echo This may take 2-3 minutes...
pip install -r requirements-exe.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Check your internet connection and try again
    pause
    exit /b 1
)
echo.

REM Clean previous builds
echo Cleaning previous builds...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
echo.

REM Build with PyInstaller
echo ===============================================
echo   Building executable with PyInstaller...
echo ===============================================
echo.
echo This may take 5-10 minutes...
echo.

pyinstaller ShiftHandoverApp.spec
if errorlevel 1 (
    echo.
    echo ===============================================
    echo   BUILD FAILED!
    echo ===============================================
    echo.
    echo Common issues:
    echo  1. GTK3 path in ShiftHandoverApp.spec is incorrect
    echo     ^(Update line 33: gtk_path = 'C:/GTK3'^)
    echo.
    echo  2. GTK3 not installed
    echo     Download from: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
    echo.
    echo  3. Antivirus blocking PyInstaller
    echo     Temporarily disable antivirus and try again
    echo.
    pause
    exit /b 1
)

REM Check if exe was created
if exist "dist\ShiftHandoverApp\ShiftHandoverApp.exe" (
    echo.
    echo ===============================================
    echo   BUILD SUCCESSFUL!
    echo ===============================================
    echo.
    echo Executable location:
    echo   %CD%\dist\ShiftHandoverApp\
    echo.
    echo File size:
    dir "dist\ShiftHandoverApp\ShiftHandoverApp.exe" | find "ShiftHandoverApp.exe"
    echo.
    echo To test:
    echo   cd dist\ShiftHandoverApp
    echo   ShiftHandoverApp.exe
    echo.
) else (
    echo.
    echo ===============================================
    echo   BUILD INCOMPLETE!
    echo ===============================================
    echo.
    echo The exe file was not created.
    echo Check the error messages above.
    echo.
)

pause
