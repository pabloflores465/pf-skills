@echo off
rem Doble clic para levantar el sistema en Windows (Docker Desktop debe estar abierto).
rem Acepta las mismas opciones que start.ps1, p. ej.: start.cmd -Estado
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start.ps1" %*
if errorlevel 1 pause
