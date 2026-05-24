@echo off
REM Build LSCtoJPG.exe - AUTO FIX VERSION
REM Ini bakal fix PATH otomatis dan kasih error jelas

title Build LSCtoJPG.exe

echo ========================================
echo Build LSCtoJPG.exe
echo ========================================
echo.

cd /d "%~dp0"
echo Folder: %CD%
echo.

REM ========================================
REM STEP 1: Find and Setup Python
REM ========================================
echo Step 1: Setup Python...
echo.

REM Check if python command works
python --version >nul 2>&1
if not errorlevel 1 (
    echo [OK] Python found in PATH
    goto :python_found
)

echo [INFO] Python not in PATH, searching...

REM Try common locations
if exist "C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64\python.exe" (
    set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64
    goto :python_found_manual
)

if exist "C:\Users\Daffa\AppData\Local\Programs\Python\Python314\python.exe" (
    set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Programs\Python\Python314
    goto :python_found_manual
)

if exist "C:\Users\Daffa\AppData\Local\Programs\Python\Python312\python.exe" (
    set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Programs\Python\Python312
    goto :python_found_manual
)

if exist "C:\Users\Daffa\AppData\Local\Programs\Python\Python311\python.exe" (
    set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Programs\Python\Python311
    goto :python_found_manual
)

if exist "C:\Python314\python.exe" (
    set PYTHON_HOME=C:\Python314
    goto :python_found_manual
)

if exist "C:\Python312\python.exe" (
    set PYTHON_HOME=C:\Python312
    goto :python_found_manual
)

echo.
echo [ERROR] Python not found!
echo.
echo Please install Python from:
echo https://www.python.org/downloads/
echo.
echo Make sure to check "Add Python to PATH" during installation!
echo.
pause
exit /b 1

:python_found_manual
echo [OK] Found Python at: %PYTHON_HOME%
set PATH=%PYTHON_HOME%;%PYTHON_HOME%\Scripts;%PATH%
python --version

:python_found
echo.

REM ========================================
REM STEP 2: Verify Python Works
REM ========================================
echo Step 2: Verify Python...
echo.

python -c "print('Python OK!')" >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not working correctly!
    echo.
    pause
    exit /b 1
)

echo [OK] Python working
echo.

REM ========================================
REM STEP 3: Check Requirements
REM ========================================
echo Step 3: Check requirements...
echo.

if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found!
    echo Make sure this script is in the project folder.
    echo.
    dir
    echo.
    pause
    exit /b 1
)

echo [OK] requirements.txt found
echo.

REM ========================================
REM STEP 4: Install Dependencies
REM ========================================
echo Step 4: Install dependencies...
echo.

python -m pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo [WARNING] Some dependencies may have failed to install
) else (
    echo [OK] Dependencies installed
)
echo.

REM ========================================
REM STEP 5: Install PyInstaller
REM ========================================
echo Step 5: Install PyInstaller...
echo.

python -m pip install pyinstaller --quiet
if errorlevel 1 (
    echo [ERROR] Failed to install PyInstaller!
    echo.
    pause
    exit /b 1
)

echo [OK] PyInstaller installed
echo.

REM ========================================
REM STEP 6: Clean Previous Builds
REM ========================================
echo Step 6: Clean previous builds...
echo.

if exist "build" (
    rmdir /s /q build
    echo [OK] Removed build folder
)

if exist "dist" (
    rmdir /s /q dist
    echo [OK] Removed dist folder
)

if exist "*.spec" (
    del /q *.spec
    echo [OK] Removed old spec files
)

echo.

REM ========================================
REM STEP 7: Build Executable
REM ========================================
echo Step 7: Building executable...
echo.
echo This will take 1-2 minutes...
echo.

if not exist "main.py" (
    echo [ERROR] main.py not found!
    echo.
    pause
    exit /b 1
)

echo [INFO] Starting PyInstaller...
echo.

python -m PyInstaller --name "LSCtoJPG" --onefile --windowed ^
    --add-data "src;src" ^
    --hidden-import customtkinter ^
    --hidden-import PIL ^
    --hidden-import PIL.Image ^
    --hidden-import PIL.ImageTk ^
    --hidden-import tkinter ^
    --hidden-import darkdetect ^
    --hidden-import packaging ^
    --hidden-import ctypes ^
    --clean ^
    --noconfirm ^
    main.py

set BUILD_RESULT=%errorlevel%

echo.

REM ========================================
REM STEP 8: Check Result
REM ========================================
echo Step 8: Check result...
echo.

if %BUILD_RESULT% neq 0 (
    echo [ERROR] Build failed with error code %BUILD_RESULT%!
    echo.
    echo Common fixes:
    echo 1. Make sure all source files exist
    echo 2. Run: python -m pip install --upgrade pyinstaller
    echo 3. Check if src folder exists
    echo.
    dir src
    echo.
    pause
    exit /b 1
)

if not exist "dist\LSCtoJPG.exe" (
    echo [ERROR] dist\LSCtoJPG.exe not found!
    echo Build may have failed silently.
    echo.
    echo Check dist folder:
    dir dist 2>nul
    echo.
    pause
    exit /b 1
)

echo [SUCCESS] Build completed!
echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo File: dist\LSCtoJPG.exe
echo.
dir dist\LSCtoJPG.exe
echo.

REM Ask to test
set /p TEST_RUN="Test run now? (Y/N): "
if /i "%TEST_RUN%"=="Y" (
    echo.
    echo Starting application...
    echo.
    start "" "dist\LSCtoJPG.exe"
    echo.
    echo Application started!
    echo Check if it opens correctly.
    echo If it closes immediately, check error_log.txt
)

echo.
echo ========================================
echo Done!
echo ========================================
echo.
pause
