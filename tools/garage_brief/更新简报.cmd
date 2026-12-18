@echo off
setlocal
chcp 65001 >nul
pushd "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
    python -X utf8 brief.py
) else (
    py -3 -X utf8 brief.py
)
if errorlevel 1 (
    pause
    popd
    exit /b 1
)
start "" "dist\index.html"
popd
