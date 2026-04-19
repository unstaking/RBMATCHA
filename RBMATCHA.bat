@echo off
title RBMATCHA
mode con: cols=105 lines=35
color 0A
cls

echo [+] INITIALIZING SECURE LINK...
powershell -Command "Write-Host '[-] Accessing System Kernels...' -NoNewline; Start-Sleep -m 400; Write-Host ' [OK]' -ForegroundColor Green"
powershell -Command "Write-Host '[-] Loading RBMATCHA Modules...' -NoNewline; Start-Sleep -m 600; Write-Host ' [READY]' -ForegroundColor Green"
powershell -Command "Write-Host '[-] Establishing Neural Interface...' -NoNewline; Start-Sleep -m 400; Write-Host ' [ESTABLISHED]' -ForegroundColor Green"
timeout /t 1 >nul

cls
python "%~dp0rbmatcha.py"
pause
