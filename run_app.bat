@echo off
title Personal Health Tracker
echo ===============================================
echo    Personal Health Tracker - Streamlit App
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Check if streamlit is installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    echo.
    pip install -r requirements.txt
    echo.
)

echo Starting the application...
echo.
echo The app will open in your default browser.
echo If it doesn't open automatically, go to: http://localhost:8501
echo.
echo To stop the app, close this window or press Ctrl+C
echo.

streamlit run app.py

echo.
echo Application stopped.
pause