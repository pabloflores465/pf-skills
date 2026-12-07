@echo off
rem Double-click to bring up the system on Windows (Docker Desktop must be open).
rem Accepts the same options as start.ps1, e.g.: start.cmd -Status
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start.ps1" %*
if errorlevel 1 pause
