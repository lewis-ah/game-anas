#!/usr/bin/env python3
"""
Dependency Fixer for Tic Tac Toe Game
This script fixes common dependency issues
"""

import subprocess
import sys

def run_command(command):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def fix_bcrypt():
    """Fix bcrypt version issues"""
    print("🔧 Fixing bcrypt dependency...")
    
    # Uninstall current bcrypt
    success, output = run_command("pip uninstall bcrypt -y")
    if success:
        print("✅ Uninstalled old bcrypt")
    
    # Install compatible bcrypt
    success, output = run_command("pip install bcrypt==4.0.1")
    if success:
        print("✅ Installed compatible bcrypt version")
        return True
    else:
        print(f"❌ Failed to install bcrypt: {output}")
        return False

def upgrade_dependencies():
    """Upgrade all dependencies"""
    print("🔄 Upgrading dependencies...")
    
    success, output = run_command("pip install --upgrade -r requirements.txt")
    if success:
        print("✅ Dependencies upgraded successfully")
        return True
    else:
        print(f"❌ Failed to upgrade dependencies: {output}")
        return False

def main():
    """Main function"""
    print("🔧 Tic Tac Toe Game - Dependency Fixer")
    print("=" * 50)
    
    print("1. Fixing bcrypt version...")
    if fix_bcrypt():
        print("✅ bcrypt fixed!")
    else:
        print("❌ bcrypt fix failed")
    
    print("\n2. Upgrading all dependencies...")
    if upgrade_dependencies():
        print("✅ Dependencies upgraded!")
    else:
        print("❌ Dependency upgrade failed")
    
    print("\n" + "=" * 50)
    print("🎯 Next steps:")
    print("1. Try running the game again: python main.py")
    print("2. If still有问题, try: pip install --force-reinstall -r requirements.txt")
    print("3. Or create a new virtual environment")

if __name__ == "__main__":
    main()

