@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
 echo Run setup_annie_orb.ps1 from the repository folder first.
 pause
 exit /b 1
)
set "ANNIE_PIPER_MODEL=%~dp0..\models\piper\en_US-hfc_female-medium.onnx"
".venv\Scripts\python.exe" -m annie.launcher %*
if errorlevel 1 pause
