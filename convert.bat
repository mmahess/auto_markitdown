@echo off
:: Enable UTF-8 encoding in console for proper rendering of special characters (e.g. checkmarks)
chcp 65001 > nul
set PYTHONIOENCODING=utf-8

:: Determine the directory where this batch file is located (includes trailing backslash)
set "PROJECT_DIR=%~dp0"

:: Check if the virtual environment exists
if not exist "%PROJECT_DIR%.venv" (
    echo ==================================================
    echo First-run Setup: Creating Python virtual environment...
    echo ==================================================
    python -m venv "%PROJECT_DIR%.venv"
    if %ERRORLEVEL% neq 0 (
        echo Error: Failed to create virtual environment. Please make sure Python is installed and in your PATH.
        pause
        exit /b %ERRORLEVEL%
    )
    
    echo Installing dependencies...
    call "%PROJECT_DIR%.venv\Scripts\activate.bat"
    python -m pip install --upgrade pip
    python -m pip install -r "%PROJECT_DIR%requirements.txt"
    if %ERRORLEVEL% neq 0 (
        echo Error: Failed to install dependencies.
        pause
        exit /b %ERRORLEVEL%
    )
    copy /y "%PROJECT_DIR%requirements.txt" "%PROJECT_DIR%.venv\requirements_installed.txt" > nul
    echo Setup complete!
    echo ==================================================
    echo.
) else (
    :: Activate existing virtual environment
    call "%PROJECT_DIR%.venv\Scripts\activate.bat"
)

:: Check if requirements have changed or need to be updated
set "REQS_INSTALLED_MARKER=%PROJECT_DIR%.venv\requirements_installed.txt"
set "REQS_FILE=%PROJECT_DIR%requirements.txt"
set "NEED_INSTALL=0"

if not exist "%REQS_INSTALLED_MARKER%" set "NEED_INSTALL=1"
if exist "%REQS_INSTALLED_MARKER%" (
    fc "%REQS_FILE%" "%REQS_INSTALLED_MARKER%" > nul 2>&1
    if %ERRORLEVEL% neq 0 set "NEED_INSTALL=1"
)

if "%NEED_INSTALL%"=="1" (
    echo ==================================================
    echo Updating dependencies...
    echo ==================================================
    python -m pip install -r "%REQS_FILE%"
    if %ERRORLEVEL% neq 0 (
        echo Error: Failed to update dependencies.
        pause
        exit /b %ERRORLEVEL%
    )
    copy /y "%REQS_FILE%" "%REQS_INSTALLED_MARKER%" > nul
    echo Dependencies updated successfully!
    echo ==================================================
    echo.
)

:: Run the conversion script, forwarding all dragged-and-dropped file paths
python "%PROJECT_DIR%convert.py" %*

:: If conversion succeeds (exit code 0), auto-close in 3 seconds. Otherwise, pause.
if %ERRORLEVEL% equ 0 (
    echo.
    echo Conversion finished successfully. Closing in 3 seconds...
    ping 127.0.0.1 -n 4 > nul
) else (
    echo.
    echo Something went wrong or no files were provided.
    pause
)
