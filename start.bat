@echo off
chcp 65001 >nul
echo 正在启动烟花动画定时器...
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python！
    echo 请安装 Python 3.7 或更高版本：https://www.python.org/downloads/
    pause
    exit /b 1
)

pythonw.exe firework.py

if errorlevel 1 (
    echo.
    echo [错误] 程序运行失败
    pause
)
