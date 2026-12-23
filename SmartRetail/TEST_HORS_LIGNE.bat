@echo off
cd /d "%~dp0"
chcp 65001 >nul
python streaming\SmartRetail_Test_Streaming.py --dry-run
pause
