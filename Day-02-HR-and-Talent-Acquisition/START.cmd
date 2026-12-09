@echo off
setlocal
cd /d "%~dp0"
set "APP_PYTHON=%~dp0.venv\Scripts\python.exe"
if /i "%~1"=="--install" (
  where py >nul 2>nul || (echo Install Python 3.12 or use an existing runtime. & exit /b 1)
  if not exist "%APP_PYTHON%" py -3.12 -m venv .venv
  if not exist "%APP_PYTHON%" exit /b 1
  "%APP_PYTHON%" -m pip install -r requirements.txt
  exit /b
)
if defined TALENT_PYTHON set "APP_PYTHON=%TALENT_PYTHON%"
if not exist "%APP_PYTHON%" (echo Run START.cmd --install or set TALENT_PYTHON to an existing Python executable. & exit /b 1)
if not defined TALENT_PORT set "TALENT_PORT=3102"
if "%~1"=="" echo Open http://127.0.0.1:%TALENT_PORT% and press Ctrl+C here to stop.
"%APP_PYTHON%" application\app.py %*
exit /b %ERRORLEVEL%
