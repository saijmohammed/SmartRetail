@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install -r streaming\requirements.txt
if errorlevel 1 goto failed
if exist "data\favorita\items.csv" if exist "data\favorita\stores.csv" goto catalog
".venv\Scripts\python.exe" streaming\SmartRetail_Test_Streaming.py
if errorlevel 1 goto failed
goto done
:catalog
".venv\Scripts\python.exe" streaming\SmartRetail_Test_Streaming.py --catalog data\favorita
if errorlevel 1 goto failed
:done
pause
exit /b 0
:failed
echo Une erreur est survenue. Vérifiez Python, Internet ou la chaîne Event Hub.
pause
exit /b 1
