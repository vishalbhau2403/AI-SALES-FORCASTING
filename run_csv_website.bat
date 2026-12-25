@echo off
title Multi-CSV Ingestion Web Portal - AI Sales Forecasting
color 0A
cls

cd /d "%~dp0"

if exist "%~dp0.venv\Scripts\python.exe" (
    set "PY_CMD=%~dp0.venv\Scripts\python.exe"
) else if exist "%~dp0..\.venv\Scripts\python.exe" (
    set "PY_CMD=%~dp0..\.venv\Scripts\python.exe"
) else (
    set "PY_CMD=python"
)

echo =========================================================================
echo       AI SALES FORECASTING - MULTI-CSV INGESTION WEB PORTAL
echo =========================================================================
echo.
echo Launching Web Portal on http://localhost:8501 ...
echo Drop multiple CSV files, preview schema, deduplicate, and merge into master dataset.
echo.

"%PY_CMD%" -m streamlit run csv_upload_portal.py

pause
