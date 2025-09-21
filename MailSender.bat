@echo off
chcp 65001 >nul
title Mail Sender - Game Promotion System

echo ========================================
echo    Game Promotion Mail System
echo ========================================
echo.

REM Kill existing Streamlit processes more thoroughly
echo Cleaning up existing processes...

REM Kill by port 8501
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8501') do (
    echo Terminating process %%a...
    taskkill /PID %%a /F 2>nul
)

REM Kill any streamlit processes
taskkill /F /IM streamlit.exe 2>nul

REM Kill python processes running app.py
wmic process where "commandline like '%%app.py%%' and name='python.exe'" delete 2>nul

REM Wait a moment for processes to fully terminate
timeout /t 2 /nobreak >nul

echo Starting application...
echo Browser will open automatically.
echo.
echo [To Exit]
echo - Close this window or press Ctrl+C
echo ========================================
echo.

REM Run Streamlit
python -m streamlit run app.py --server.address localhost --server.port 8501 --browser.gatherUsageStats false

REM Cleanup on exit
echo.
echo Shutting down...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8501') do (
    taskkill /PID %%a /F 2>nul
)

timeout /t 2 >nul
exit