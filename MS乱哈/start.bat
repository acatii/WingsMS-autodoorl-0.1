@echo off
chcp 65001 >nul
echo ========================================
echo WingsMS冒险岛私服 自动化挂机助手
echo 适配DD64.dll驱动版本
echo ========================================
echo.
echo [提示] 正在检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到Python环境！请先安装Python 3.10+
    echo.
    pause
    exit
)
echo [成功] Python环境检测正常
echo.
echo [提示] 正在检查DD64.dll驱动文件...
if not exist "DD64.dll" (
    echo [错误] 未检测到DD64.dll文件！
    echo 请把你的DD64.dll文件放到脚本文件夹里，和main.py同目录
    echo.
    pause
    exit
)
echo [成功] DD64.dll驱动文件检测正常
echo.
echo [提示] 正在检查依赖库...
pip show opencv-python >nul 2>&1
if %errorlevel% neq 0 (
    echo [提示] 正在自动安装依赖库，请稍候...
    pip install -r requirements.txt
)
echo [成功] 依赖库检查正常
echo.
echo [重要] 必须以管理员身份运行此脚本！否则驱动无法生效
echo [提示] 正在启动程序...
echo.
python main.py
if %errorlevel% neq 0 (
    echo.
    echo [错误] 程序运行出错，请按以下步骤排查：
    echo 1. 确认右键以【管理员身份】运行了此脚本
    echo 2. 确认DD64.dll文件放在脚本文件夹内，且已解除锁定
    echo 3. 确认DD64.dll是64位版本，和Python版本匹配
    echo 4. 检查杀毒软件是否隔离/删除了dll文件
    echo.
    pause
)