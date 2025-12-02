@echo off
echo Starting Social Listening Tool...

:: Logic to find python (simplified from setup)
set PYTHON_CMD=python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if %errorlevel% equ 0 (
        set PYTHON_CMD=py
    ) else (
        :: Fallback to trying to find it again or just asking user to run setup first
        if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" set PYTHON_CMD="%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
        if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" set PYTHON_CMD="%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
        if exist "%LOCALAPPDATA%\Programs\Python\Python39\python.exe" set PYTHON_CMD="%LOCALAPPDATA%\Programs\Python\Python39\python.exe"
    )
)

echo Using Python: %PYTHON_CMD%

echo Starting Dashboard (Streamlit)...
start "Dashboard" %PYTHON_CMD% -m streamlit run dashboard/app.py

echo Starting Crawler Pipeline...
%PYTHON_CMD% main.py

pause
