#!/usr/bin/env python3
"""
Port Checker and Killer for Tic Tac Toe Game
This script checks if port 8080 is in use and kills the process if needed
"""

import os
import sys
import subprocess
import platform

def check_port_8080():
    """Check if port 8080 is in use"""
    system = platform.system().lower()
    
    try:
        if system == "windows":
            # Windows command
            result = subprocess.run(
                ["netstat", "-ano"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            lines = result.stdout.split('\n')
            for line in lines:
                if ':8080' in line and 'LISTENING' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        return int(pid)
        else:
            # Linux/Mac command
            result = subprocess.run(
                ["lsof", "-ti:8080"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            if result.stdout.strip():
                return int(result.stdout.strip())
    except subprocess.CalledProcessError:
        pass
    except Exception as e:
        print(f"Error checking port: {e}")
    
    return None

def kill_process(pid):
    """Kill process by PID"""
    system = platform.system().lower()
    
    try:
        if system == "windows":
            subprocess.run(["taskkill", "/PID", str(pid), "/F"], check=True)
        else:
            subprocess.run(["kill", "-9", str(pid)], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error killing process {pid}: {e}")
        return False

def main():
    """Main function"""
    print("🔍 Checking if port 8080 is in use...")
    
    pid = check_port_8080()
    
    if pid:
        print(f"⚠️  Port 8080 is in use by process {pid}")
        response = input("🗑️  Kill this process? (y/n): ").lower().strip()
        
        if response in ['y', 'yes']:
            print(f"🔄 Killing process {pid}...")
            if kill_process(pid):
                print("✅ Process killed successfully!")
                print("🚀 You can now start the game server")
            else:
                print("❌ Failed to kill process")
                print("💡 Try running as administrator or manually kill the process")
        else:
            print("ℹ️  Process not killed. Please stop the server manually or use a different port.")
    else:
        print("✅ Port 8080 is available!")
        print("🚀 You can start the game server now")

if __name__ == "__main__":
    main()

