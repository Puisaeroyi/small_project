@echo off
REM Build script for Shift Handover PDF Generator
REM This script must be run on Windows with Python and GTK3 installed

echo ===============================================
echo   Shift Handover PDF Generator - Build Script
echo ===============================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

python --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        echo Please ensure Python 3.11+ is installed correctly
        echo Try running: python -m pip install --upgrade pip
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

REM Check if activation script exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment activation script not found
    echo Expected location: venv\Scripts\activate.bat
    echo Current directory: %CD%
    echo.
    echo Possible fixes:
    echo 1. Delete the venv folder and run this script again
    echo 2. Manually create venv: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    echo Try deleting venv folder and running script again
    pause
    exit /b 1
)
echo Virtual environment activated!
echo.

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements-exe.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Clean previous builds
echo.
echo Cleaning previous builds...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist

REM Build with PyInstaller
echo.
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
    echo Please check the error messages above
    echo Common issues:
    echo  - GTK3 path in ShiftHandoverApp.spec is incorrect
    echo  - Missing dependencies
    echo  - Antivirus blocking PyInstaller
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
    echo To test:
    echo   1. Navigate to dist\ShiftHandoverApp\
    echo   2. Double-click ShiftHandoverApp.exe
    echo   3. Browser should open automatically
    echo.
    echo To distribute:
    echo   - Zip the entire "dist\ShiftHandoverApp" folder
    echo   - Share the zip file with users
    echo   - Users extract and run ShiftHandoverApp.exe
    echo.
) else (
    echo.
    echo ===============================================
    echo   BUILD INCOMPLETE!
    echo ===============================================
    echo.
    echo The exe file was not created. Check logs above.
    echo.
)

pause
