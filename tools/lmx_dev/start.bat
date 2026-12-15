@echo off
setlocal
set "LMX_DEV_ROOT=%~dp0..\.."
if defined LMX_DEV_PYTHON goto use_python
set "LMX_DEV_PYTHON=%LMX_DEV_ROOT%\.venv\lmx-dev\Scripts\python.exe"
if exist "%LMX_DEV_PYTHON%" goto use_python
set "LMX_DEV_PYTHON=python"
:use_python
"%LMX_DEV_PYTHON%" -B "%~dp0entry.py" --root "%LMX_DEV_ROOT%" serve
exit /b %errorlevel%
