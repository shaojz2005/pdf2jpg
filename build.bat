@echo off
setlocal EnableExtensions

REM Change to script directory
pushd "%~dp0"

REM Ensure Python is available
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
  echo Python not found in PATH.
  popd
  exit /b 1
)

REM Create venv if missing
if not exist "venv" (
  python -m venv venv
)

call "venv\Scripts\activate.bat"

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pyinstaller

pyinstaller -F -n pdf2jpg --collect-all fitz --collect-all pymupdf main.py
if %ERRORLEVEL% NEQ 0 (
  echo Build failed.
  popd
  exit /b %ERRORLEVEL%
)

echo Build succeeded: %CD%\dist\pdf2jpg.exe
popd
exit /b 0