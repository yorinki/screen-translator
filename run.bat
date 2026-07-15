@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ================================
echo   Screen Translator (截屏翻译)
echo   Ctrl+Shift+T = 截屏翻译
echo ================================
echo.
python main.py
pause
