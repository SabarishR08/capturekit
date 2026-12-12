@echo off
cd /d "%~dp0"
python -E launch.py
if errorlevel 1 pause
