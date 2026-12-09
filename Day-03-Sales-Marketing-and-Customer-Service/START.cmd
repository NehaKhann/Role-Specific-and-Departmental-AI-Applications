@echo off
setlocal
cd /d "%~dp0"
if not defined C360_PYTHON set "C360_PYTHON=%~dp0.venv\Scripts\python.exe"
if not defined C360_PORT set "C360_PORT=3103"
if not exist "%C360_PYTHON%" (echo Set C360_PYTHON or install the project virtual environment. & exit /b 1)
echo Customer360 AI: http://127.0.0.1:%C360_PORT% - Ctrl+C to stop.
"%C360_PYTHON%" application\app.py
exit /b %ERRORLEVEL%
