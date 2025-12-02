@echo off
echo ==========================================
echo Social Listening Tool - Setup Helper
echo ==========================================
echo.

set PYTHON_CMD=

:: 1. Try 'python' command
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] 'python' command found.
    set PYTHON_CMD=python
    goto :found
)

:: 2. Try 'py' launcher
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] 'py' launcher found.
    set PYTHON_CMD=py
    goto :found
)

:: 3. Check common install locations (User scope)
echo Checking common installation paths...
for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
    if exist "%%D\python.exe" (
        echo [OK] Found Python at: %%D
        set PYTHON_CMD="%%D\python.exe"
        goto :found
    )
)

:: 4. Check common install locations (System scope)
for /d %%D in ("C:\Python3*") do (
    if exist "%%D\python.exe" (
        echo [OK] Found Python at: %%D
        set PYTHON_CMD="%%D\python.exe"
        goto :found
    )
)

:: 5. If not found, ask user
echo.
echo [ERROR] Python not found in standard locations.
echo Please find your 'python.exe' (e.g., C:\Python39\python.exe)
echo You can find it by right-clicking your Python shortcut -> Open File Location.
echo.
set /p PYTHON_CMD="Enter full path to python.exe: "

:found
echo.
echo Using Python: %PYTHON_CMD%
%PYTHON_CMD% --version
echo.

echo [1/4] Upgrading build tools...
%PYTHON_CMD% -m pip install --upgrade pip setuptools wheel

echo.
echo [2/4] Installing dependencies...
echo Attempting standard installation...
%PYTHON_CMD% -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] Standard installation failed.
    echo This is likely because Python 3.15 is very new.
    echo Attempting to install PRE-RELEASE versions (beta/nightly) of libraries...
    echo.
    %PYTHON_CMD% -m pip install --pre -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo [ERROR] Failed to install dependencies even with --pre flag.
        echo.
        echo CRITICAL: Python 3.15 is likely too new for these libraries (numpy/pandas).
        echo There are no compatible files available yet.
        echo.
        echo You MUST install an older Python version (3.11 or 3.12) to run this tool.
        pause
        exit /b
    )
)

echo.
echo [3/4] Installing Playwright browsers...
%PYTHON_CMD% -m playwright install
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install Playwright.
    pause
    exit /b
)

echo.
echo [4/4] Verifying Setup...
%PYTHON_CMD% verify_setup.py

echo.
echo ==========================================
echo Setup Complete!
echo You can now run 'run_app.bat' to start the tool.
echo ==========================================
pause
