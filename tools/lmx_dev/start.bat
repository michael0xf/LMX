@echo off
setlocal
set "LMX_DEV_ROOT=%~dp0..\.."
if not defined LMX_DEV_PYTHON set "LMX_DEV_PYTHON=%LMX_DEV_ROOT%\build2\lmx_dev\venv\Scripts\python.exe"
if not exist "%LMX_DEV_PYTHON%" set "LMX_DEV_PYTHON=python"
"%LMX_DEV_PYTHON%" -B "%~dp0entry.py" --root "%LMX_DEV_ROOT%" serve
exit /b %errorlevel%
