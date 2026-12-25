@echo off
title AI Sales Forecasting & Demand Intelligence Platform
color 0B
cls

setlocal enabledelayedexpansion
cd /d "%~dp0"

if exist "%~dp0.venv\Scripts\python.exe" (
    set "PY_CMD=%~dp0.venv\Scripts\python.exe"
) else if exist "%~dp0..\.venv\Scripts\python.exe" (
    set "PY_CMD=%~dp0..\.venv\Scripts\python.exe"
) else (
    set "PY_CMD=python"
)

echo =========================================================================
echo       AI SALES FORECASTING & DEMAND INTELLIGENCE PLATFORM
echo          Enterprise Multi-Store Time-Series ML System
echo =========================================================================
echo.
echo Using Python Environment: %PY_CMD%
echo.
echo Please select an operation:
echo   [1] Launch Simple Forecaster App (Fast, Clean, 1-Page UI) [RECOMMENDED]
echo   [2] Launch College Presentation Dashboard (Multi-View & Submit Mode)
echo   [3] Launch Enterprise Executive Web Dashboard (Full 7-Tab Platform)
echo   [4] Start Enterprise REST API Microservice (http://127.0.0.1:5000)
echo   [5] Retrain & Benchmark ML Models (Out-of-Time Chronological CV)
echo   [6] Run Automated Unit & Integration Tests (pytest)
echo   [7] Launch Multi-CSV Ingestion Web Portal (csv_upload_portal.py) [NEW WEBSITE]
echo   [8] Run CLI Tool for Merging CSV Files (merge_csv.py)
echo   [9] Regenerate Enterprise Multi-Store Relational Datasets
echo   [10] Exit
echo.
set /p opt="Enter your choice (1-10): "

if "%opt%"=="1" (
    cls
    echo Starting Simple Sales Forecasting App...
    echo Open your browser at http://localhost:8501
    "%PY_CMD%" -m streamlit run simple_app.py
    pause
    goto end
)

if "%opt%"=="2" (
    cls
    echo Starting Simple College Presentation & Viva Mode Dashboard...
    echo Open your browser at http://localhost:8501
    "%PY_CMD%" -m streamlit run college_dashboard.py
    pause
    goto end
)

if "%opt%"=="3" (
    cls
    echo Starting Enterprise Executive Dashboard...
    echo Open your browser at http://localhost:8501
    "%PY_CMD%" -m streamlit run app.py
    pause
    goto end
)

if "%opt%"=="4" (
    cls
    echo Starting Enterprise REST API Microservice on http://127.0.0.1:5000 ...
    "%PY_CMD%" api.py
    pause
    goto end
)

if "%opt%"=="5" (
    cls
    echo Benchmarking ML Algorithms with Chronological Out-of-Time Backtesting...
    "%PY_CMD%" train_model.py
    pause
    goto end
)

if "%opt%"=="6" (
    cls
    echo Running Complete Automated Test Suite (pytest)...
    "%PY_CMD%" -m pytest -v
    pause
    goto end
)

if "%opt%"=="7" (
    cls
    echo Starting Multi-CSV Ingestion Web Portal...
    echo Open your browser at http://localhost:8501
    "%PY_CMD%" -m streamlit run csv_upload_portal.py
    pause
    goto end
)

if "%opt%"=="8" (
    cls
    echo Scanning and merging multiple CSV files into project dataset...
    echo (Drop files in dataset\raw_csvs\ or pass as arguments)
    "%PY_CMD%" merge_csv.py
    pause
    goto end
)

if "%opt%"=="9" (
    cls
    echo Generating High-Fidelity Enterprise Multi-Store Datasets...
    "%PY_CMD%" -m src.data_pipeline
    echo Retraining models on new data...
    "%PY_CMD%" train_model.py
    pause
    goto end
)

:end
