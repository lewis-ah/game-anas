@echo off
title Tic Tac Toe Game Server
color 0A

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    🎮 TIC TAC TOE GAME 🎮                    ║
echo ║                        Online Multiplayer                     ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 🚀 Starting Tic Tac Toe Game Server...
echo.

echo ================================================================
echo 🎯 SERVER INFORMATION:
echo ================================================================
echo 📍 Local URL:     http://localhost:8080
echo 🌐 Network URL:    http://0.0.0.0:8080
echo 📱 Open browser:   http://localhost:8080
echo ================================================================
echo.

echo 💡 TIPS:
echo    • Open your browser and go to: http://localhost:8080
echo    • Register a new account or login with existing one
echo    • Create a room or join an existing room
echo    • Share the room ID with friends to play together
echo.

echo 🛑 To stop the server, press Ctrl+C
echo ================================================================
echo.

set /p open_browser="🌐 Open browser automatically? (y/n): "
if /i "%open_browser%"=="y" (
    echo 🌐 Opening browser in 3 seconds...
    timeout /t 3 /nobreak >nul
    start http://localhost:8080
)

echo 🚀 Starting server...
echo.

REM Check if port 8080 is in use
netstat -ano | findstr :8080 >nul
if %errorlevel% equ 0 (
    echo ⚠️  Port 8080 is already in use!
    echo 💡 Solutions:
    echo    1. Run 'python check_port.py' to kill the process
    echo    2. Or manually stop the server and try again
    echo    3. Or use a different port
    echo.
    set /p use_port_8081="🔧 Try port 8081 instead? (y/n): "
    if /i "%use_port_8081%"=="y" (
        echo 🚀 Starting server on port 8081...
        echo 📍 New URL: http://localhost:8081
        set PORT=8081
    ) else (
        echo 🛑 Server not started. Please free up port 8080 first.
        pause
        exit /b 1
    )
) else (
    set PORT=8080
)

python main.py

pause
