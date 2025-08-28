#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Clear screen
clear

echo -e "${GREEN}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                    🎮 TIC TAC TOE GAME 🎮                    ║"
echo "║                        Online Multiplayer                     ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

echo -e "${YELLOW}🚀 Starting Tic Tac Toe Game Server...${NC}"
echo

echo -e "${BLUE}================================================================"
echo "🎯 SERVER INFORMATION:"
echo "================================================================"
echo -e "📍 Local URL:     ${GREEN}http://localhost:8080${NC}"
echo -e "🌐 Network URL:    ${GREEN}http://0.0.0.0:8080${NC}"
echo -e "📱 Open browser:   ${GREEN}http://localhost:8080${NC}"
echo -e "${BLUE}================================================================"
echo -e "${NC}"

echo -e "${YELLOW}💡 TIPS:${NC}"
echo "   • Open your browser and go to: http://localhost:8080"
echo "   • Register a new account or login with existing one"
echo "   • Create a room or join an existing room"
echo "   • Share the room ID with friends to play together"
echo

echo -e "${RED}🛑 To stop the server, press Ctrl+C${NC}"
echo -e "${BLUE}================================================================"
echo -e "${NC}"

# Ask if user wants to open browser automatically
read -p "🌐 Open browser automatically? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}🌐 Opening browser in 3 seconds...${NC}"
    sleep 3
    if command -v xdg-open &> /dev/null; then
        xdg-open http://localhost:8080
    elif command -v open &> /dev/null; then
        open http://localhost:8080
    else
        echo -e "${RED}❌ Could not open browser automatically${NC}"
    fi
fi

echo -e "${GREEN}🚀 Starting server...${NC}"
echo

# Run the Python application
python3 main.py

