# 🔧 Error Solutions Guide

## 🚨 Common Errors and Solutions

### **1. Port 8080 Already in Use**
```
ERROR: [Errno 10048] error while attempting to bind on address ('0.0.0.0', 8080)
```

**Solutions:**
```bash
# Method 1: Use the port checker script
python check_port.py

# Method 2: Manual Windows command
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# Method 3: Use different port
# Edit main.py and change port 8080 to 8081
```

### **2. Deprecation Warning**
```
DeprecationWarning: on_event is deprecated, use lifespan event handlers instead.
```

**Status:** ✅ **FIXED** - Already updated in main.py

### **3. bcrypt Version Error**
```
(trapped) error reading bcrypt version
AttributeError: module 'bcrypt' has no attribute '__about__'
```

**Solutions:**
```bash
# Method 1: Use the dependency fixer
python fix_dependencies.py

# Method 2: Manual fix
pip uninstall bcrypt -y
pip install bcrypt==4.0.1

# Method 3: Force reinstall
pip install --force-reinstall -r requirements.txt
```

### **4. Database Error**
```
sqlite3.OperationalError: no such table
```

**Solutions:**
```bash
# Delete database and restart
rm game.db
python main.py
```

### **5. Import Error**
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solutions:**
```bash
# Install dependencies
pip install -r requirements.txt

# Or install individually
pip install fastapi uvicorn sqlalchemy jwt passlib
```

## 🛠️ Quick Fix Scripts

### **Port Checker**
```bash
python check_port.py
```
- Checks if port 8080 is in use
- Offers to kill the process automatically

### **Dependency Fixer**
```bash
python fix_dependencies.py
```
- Fixes bcrypt version issues
- Upgrades all dependencies

### **Clean Start**
```bash
# Windows
start_game.bat

# Linux/Mac
./start_game.sh

# Python
python run_app.py
```

## 🔄 Step-by-Step Troubleshooting

### **If Server Won't Start:**

1. **Check Port Usage**
   ```bash
   python check_port.py
   ```

2. **Fix Dependencies**
   ```bash
   python fix_dependencies.py
   ```

3. **Clean Database**
   ```bash
   rm game.db
   ```

4. **Try Different Port**
   - Edit `main.py` line 353: change `port=8080` to `port=8081`
   - Or use the automatic port switching in scripts

5. **Reinstall Dependencies**
   ```bash
   pip install --force-reinstall -r requirements.txt
   ```

### **If Game Doesn't Work:**

1. **Check Browser Console** (F12)
   - Look for JavaScript errors
   - Check Network tab for failed requests

2. **Check Server Logs**
   - Look for error messages in terminal
   - Check for WebSocket connection issues

3. **Test API Endpoints**
   ```bash
   python test_api.py
   ```

4. **Test Frontend**
   - Open `test_frontend.html` in browser
   - Test each function step by step

## 🎯 Prevention Tips

1. **Always stop server properly** with Ctrl+C
2. **Use virtual environment** for clean dependencies
3. **Keep dependencies updated**
4. **Check port availability** before starting

## 📞 Emergency Solutions

### **Complete Reset:**
```bash
# 1. Stop all Python processes
taskkill /f /im python.exe

# 2. Delete database
rm game.db

# 3. Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# 4. Start fresh
python main.py
```

### **Alternative Port:**
```bash
# Edit main.py and change port
# Line 353: port=8080 -> port=8081
# Then access: http://localhost:8081
```

### **Virtual Environment:**
```bash
# Create new environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run game
python main.py
```

---

**💡 Remember:** Most errors are temporary and can be fixed with the provided solutions!

