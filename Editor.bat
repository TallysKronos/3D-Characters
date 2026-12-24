@echo off
setlocal
cd /d "%~dp0"
title Editor da personagem
set "PY="
for /d %%d in ("%LOCALAPPDATA%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do call :testa "%%~d\python.exe"
for /f "delims=" %%p in ('where python 2^>nul') do call :testa "%%p"
if not defined PY goto falta
"%PY%" vtuber\editor.py %*
if errorlevel 1 pause
exit /b
:testa
if defined PY exit /b
if not exist "%~1" exit /b
"%~1" -c "import numpy" >nul 2>nul && set "PY=%~1"
exit /b
:falta
echo Nao encontrei um Python com numpy. Instale o Python 3 e rode: python -m pip install numpy pillow
pause
