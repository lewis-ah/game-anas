#!/usr/bin/env python3
"""
Tic Tac Toe Game Server Runner
This script starts the game server with clear instructions
"""

import os
import sys
import time
import webbrowser
from pathlib import Path

def print_banner():
    """Print a nice banner for the application"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                    🎮 TIC TAC TOE GAME 🎮                    ║
║                        Online Multiplayer                     ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import jwt
        import passlib
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please install required packages with: pip install -r requirements.txt")
        return False

def main():
    """Main function to run the application"""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print("🚀 Starting Tic Tac Toe Game Server...")
    print("⏳ Please wait while the server initializes...")
    print()
    
    # Import and run the main application
    try:
        from main import app
        import uvicorn
        
        print("=" * 60)
        print("🎯 SERVER INFORMATION:")
        print("=" * 60)
        print("📍 Local URL:     http://localhost:8080")
        print("🌐 Network URL:    http://0.0.0.0:8080")
        print("📱 Open browser:   http://localhost:8080")
        print("=" * 60)
        print()
        print("💡 TIPS:")
        print("   • Open your browser and go to: http://localhost:8080")
        print("   • Register a new account or login with existing one")
        print("   • Create a room or join an existing room")
        print("   • Share the room ID with friends to play together")
        print()
        print("🛑 To stop the server, press Ctrl+C")
        print("=" * 60)
        print()
        
        # Ask if user wants to open browser automatically
        try:
            open_browser = input("🌐 Open browser automatically? (y/n): ").lower().strip()
            if open_browser in ['y', 'yes']:
                print("🌐 Opening browser in 3 seconds...")
                time.sleep(3)
                webbrowser.open('http://localhost:8080')
        except KeyboardInterrupt:
            print("\n🛑 Browser opening cancelled")
        
        print("🚀 Starting server...")
        
        # Try to start server, if port is busy, suggest alternatives
        try:
            uvicorn.run(app, host="0.0.0.0", port=8080)
        except OSError as e:
            if "10048" in str(e) or "Address already in use" in str(e):
                print("❌ Port 8080 is already in use!")
                print("💡 Solutions:")
                print("   1. Run 'python check_port.py' to kill the process using port 8080")
                print("   2. Or manually stop the server and try again")
                print("   3. Or use a different port")
                
                response = input("🔧 Try port 8081 instead? (y/n): ").lower().strip()
                if response in ['y', 'yes']:
                    print("🚀 Starting server on port 8081...")
                    print("📍 New URL: http://localhost:8081")
                    uvicorn.run(app, host="0.0.0.0", port=8081)
                else:
                    print("🛑 Server not started. Please free up port 8080 first.")
            else:
                raise e
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
