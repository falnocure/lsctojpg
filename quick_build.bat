@echo off
REM Quick Build - Langsung jadi .exe tanpa test-test lagi!

echo ========================================
echo Building LSCtoJPG.exe
echo ========================================
echo.

cd /d "%~dp0"

REM Auto-fix PATH
if exist "C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64\python.exe" (
    set PYTHON_HOME=C:\Users\Daffa\AppData\Local\Python\pythoncore-3.14-64
    set PATH=%PYTHON_HOME%;%PYTHON_HOME%\Scripts;%PATH%
)

echo Cleaning...
rmdir /s /q build dist 2>nul
del /q *.spec 2>nul

echo.
echo Building...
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
    --log-level INFO ^
    main.py

echo.
if exist "dist\LSCtoJPG.exe" (
    echo ========================================
    echo SUCCESS! Build Complete!
    echo ========================================
    echo.
    echo File: dist\LSCtoJPG.exe
    echo.
    dir dist\LSCtoJPG.exe
    echo.
    echo Testing...
    timeout /t 2 >nul
    start "" "dist\LSCtoJPG.exe"
    echo.
    echo Application started!
    echo Check if it works correctly.
) else (
    echo ========================================
    echo ERROR: Build failed!
    echo ========================================
    echo.
    echo Check error messages above.
)
echo.
pause
