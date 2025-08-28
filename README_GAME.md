# 🎮 Tic Tac Toe Online Game

Aplikasi game Tic Tac Toe online multiplayer yang dibuat dengan FastAPI dan WebSocket.

## 🚀 Cara Menjalankan Aplikasi

### **Metode 1: Menggunakan Script Otomatis (Direkomendasikan)**

#### Windows:
```bash
# Double click file ini atau jalankan di Command Prompt
start_game.bat
```

#### Linux/Mac:
```bash
# Berikan permission execute terlebih dahulu
chmod +x start_game.sh

# Jalankan script
./start_game.sh
```

#### Python Script:
```bash
python run_app.py
```

### **Metode 2: Manual**

```bash
# Install dependencies (jika belum)
pip install -r requirements.txt

# Jalankan aplikasi
python main.py
```

## 📱 Akses Aplikasi

Setelah server berjalan, buka browser dan kunjungi:

**🌐 URL Aplikasi: http://localhost:8080**

## 🎯 Fitur Utama

- ✅ **Multiplayer Online**: Bermain dengan teman secara real-time
- ✅ **Room System**: Buat dan join room dengan password
- ✅ **Chat System**: Chat dengan pemain lain
- ✅ **Real-time Updates**: Game state update secara real-time
- ✅ **User Authentication**: Register dan login system
- ✅ **Responsive Design**: Bekerja di desktop dan mobile

## 🎮 Cara Bermain

### **1. Register/Login**
1. Buka http://localhost:8080
2. Register dengan username dan password
3. Login dengan credentials yang sudah dibuat

### **2. Create Room**
1. Setelah login, masukkan nama room dan password
2. Klik "Create Room"
3. Room akan dibuat dan otomatis masuk ke game

### **3. Join Room**
**Cara 1: Melalui Room List**
- Klik tombol "Join" pada room yang diinginkan
- Masukkan password room

**Cara 2: Manual dengan Room ID**
- Masukkan Room ID di field "Room ID to join"
- Masukkan password room
- Klik "Join Room"

### **4. Bermain**
- Klik pada kotak untuk membuat gerakan
- Giliran akan berganti secara otomatis
- Chat dengan pemain lain di bagian chat

## 🔧 Troubleshooting

### **Port 8080 sudah digunakan**
```bash
# Cek proses yang menggunakan port 8080
netstat -ano | findstr :8080

# Kill proses tersebut atau gunakan port lain
```

### **Dependencies tidak terinstall**
```bash
pip install -r requirements.txt
```

### **Database error**
```bash
# Hapus file database dan restart
rm game.db
python main.py
```

## 📁 Struktur File

```
game-anas/
├── main.py              # Server utama
├── static/
│   └── index.html       # Frontend aplikasi
├── start_game.bat       # Script Windows
├── start_game.sh        # Script Linux/Mac
├── run_app.py           # Script Python
├── test_api.py          # Test API
├── test_frontend.html   # Test frontend
├── requirements.txt     # Dependencies
└── README_GAME.md       # Dokumentasi ini
```

## 🌐 Network Access

Server berjalan di:
- **Local**: http://localhost:8080
- **Network**: http://0.0.0.0:8080 (untuk akses dari device lain)

## 🛑 Stop Server

Tekan **Ctrl+C** di terminal untuk menghentikan server.

## 📞 Support

Jika ada masalah, periksa:
1. Console browser (F12) untuk error messages
2. Terminal untuk server logs
3. File `TROUBLESHOOTING.md` untuk panduan lengkap

---

**🎮 Selamat Bermain! 🎮**

