@echo off
REM Build LSC to JPG Converter for Windows - ROBUST VERSION
REM Includes pre-build testing and better error handling

echo ========================================
echo Building LSC to JPG Converter
echo ========================================
echo.

cd /d "%~dp0"
echo Current directory: %CD%
echo.

REM Step 1: Find Python
echo Step 1: Finding Python...
where python >nul 2>&1
if errorlevel 1 (
    if exist "C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64\python.exe" (
        set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64
        set PATH=%PYTHON_HOME%;%PYTHON_HOME%\Scripts;%PATH%
        echo Found Python at: %PYTHON_HOME%
    ) else (
        echo ERROR: Python not found!
        echo Please install Python 3.8+ from https://python.org
        pause
        exit /b 1
    )
) else (
    echo Python found in PATH
)
echo.

REM Step 2: Test source code first
echo Step 2: Testing source code...
echo Running: python test_before_build.bat
echo.
python test_before_build.bat
if errorlevel 1 (
    echo.
    echo ========================================
    echo WARNING: Source code test failed!
    echo ========================================
    echo.
    echo Building .exe anyway, but it will probably fail too.
    echo Fix the errors first before building.
    echo.
    set /p CONTINUE="Continue building anyway? (Y/N): "
    if /i not "%CONTINUE%"=="Y" (
        echo Build cancelled.
        pause
        exit /b 1
    )
)
echo.

REM Step 3: Install dependencies
echo Step 3: Installing dependencies...
python -m pip install -r requirements.txt -q
python -m pip install pyinstaller -q
echo Done.
echo.

REM Step 4: Clean
echo Step 4: Cleaning previous builds...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "*.spec" del /q "*.spec"
echo Done.
echo.

REM Step 5: Build
echo Step 5: Building executable...
echo This may take 1-2 minutes...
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
    --icon="" ^
    --clean ^
    main.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Build failed!
    echo ========================================
    echo.
    echo Common fixes:
    echo 1. Make sure all files are in the folder
    echo 2. Run: python -m pip install --upgrade pyinstaller
    echo 3. Try: build_debug.bat for more details
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
if exist "dist\LSCtoJPG.exe" (
    echo SUCCESS: Executable created!
    echo.
    echo Location: dist\LSCtoJPG.exe
    echo.
    dir dist\LSCtoJPG.exe
    echo.
    
    REM Test run
    set /p TEST="Would you like to test run now? (Y/N): "
    if /i "%TEST%"=="Y" (
        echo.
        echo Running...
        echo.
        start "" "dist\LSCtoJPG.exe"
        echo.
        echo Application started in a new window.
        echo Check if it opens correctly!
    )
) else (
    echo WARNING: Executable not found!
    echo Build may have failed silently.
    echo Check dist folder.
)
echo.
pause
