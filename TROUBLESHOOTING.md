# Troubleshooting Guide - Room Joining Issue

## Masalah: Room tidak ditemukan saat ingin join

### Analisis Masalah

Berdasarkan testing yang telah dilakukan, masalah "room tidak ditemukan" dapat disebabkan oleh beberapa hal:

1. **Frontend tidak menampilkan room yang tersedia dengan benar**
2. **Room ID yang dimasukkan salah atau tidak valid**
3. **Room sudah penuh (current_players >= max_players)**
4. **Password room yang salah**
5. **Masalah koneksi WebSocket**

### Solusi yang Telah Diterapkan

#### 1. Perbaikan Frontend (static/index.html)

- ✅ **Error handling yang lebih baik** untuk join room
- ✅ **Logging yang lebih detail** untuk debugging
- ✅ **Validasi room yang sudah penuh**
- ✅ **WebSocket connection yang lebih robust**
- ✅ **Feedback yang lebih jelas** untuk user

#### 2. Perbaikan Backend (main.py)

- ✅ **Logging yang lebih detail** untuk debugging
- ✅ **Error handling yang lebih baik**
- ✅ **Validasi yang lebih ketat**

### Cara Menggunakan Aplikasi

#### Langkah 1: Register/Login
1. Buka aplikasi di browser
2. Register dengan username dan password
3. Login dengan credentials yang sudah dibuat

#### Langkah 2: Create Room
1. Setelah login, akan muncul section "Game Rooms"
2. Masukkan nama room dan password
3. Klik "Create Room"
4. Room akan dibuat dan otomatis masuk ke game

#### Langkah 3: Join Room
**Cara 1: Melalui Room List**
1. Di section "Available Rooms", akan muncul daftar room yang tersedia
2. Klik tombol "Join" pada room yang diinginkan
3. Masukkan password room
4. Klik "Join Room"

**Cara 2: Manual dengan Room ID**
1. Masukkan Room ID di field "Room ID to join"
2. Masukkan password room
3. Klik "Join Room"

### Testing

#### Test API Backend
```bash
python test_api.py
```

#### Test Frontend
1. Buka `test_frontend.html` di browser
2. Test setiap fungsi secara berurutan
3. Periksa console browser untuk debugging

### Debugging

#### 1. Periksa Console Browser
- Buka Developer Tools (F12)
- Lihat tab Console untuk error messages
- Periksa Network tab untuk API calls

#### 2. Periksa Server Logs
- Server akan menampilkan log detail untuk setiap operasi
- Perhatikan pesan error atau warning

#### 3. Periksa Database
```bash
# Jika menggunakan SQLite
sqlite3 game.db
.tables
SELECT * FROM rooms;
SELECT * FROM game_sessions;
```

### Kemungkinan Error dan Solusinya

#### Error: "Room not found"
- **Penyebab**: Room ID salah atau room sudah dihapus
- **Solusi**: Periksa Room ID yang benar dari daftar room

#### Error: "Incorrect password"
- **Penyebab**: Password room salah
- **Solusi**: Minta password yang benar dari pembuat room

#### Error: "Room is full"
- **Penyebab**: Room sudah memiliki 2 pemain
- **Solusi**: Buat room baru atau tunggu ada slot kosong

#### Error: "WebSocket connection error"
- **Penyebab**: Masalah koneksi WebSocket
- **Solusi**: Refresh halaman atau periksa koneksi internet

### Tips Penggunaan

1. **Selalu refresh halaman** jika ada masalah
2. **Periksa console browser** untuk error messages
3. **Gunakan Room ID yang valid** dari daftar room
4. **Pastikan password benar** sebelum join room
5. **Tunggu beberapa detik** setelah create room sebelum join

### Struktur Database

#### Tabel Rooms
- `id`: UUID room
- `name`: Nama room
- `password`: Password room
- `max_players`: Maksimal pemain (default: 2)
- `current_players`: Jumlah pemain saat ini
- `is_vs_computer`: Mode vs computer
- `created_at`: Waktu pembuatan
- `created_by`: ID pembuat room

#### Tabel Game Sessions
- `id`: UUID session
- `room_id`: ID room
- `player1_id`: ID pemain 1
- `player2_id`: ID pemain 2 (nullable)
- `game_state`: State game dalam JSON
- `current_turn`: ID pemain yang sedang bermain
- `winner`: ID pemenang (nullable)

### API Endpoints

- `POST /register` - Register user baru
- `POST /login` - Login user
- `POST /create-room` - Buat room baru
- `POST /join-room` - Join room yang ada
- `GET /rooms` - Daftar semua room
- `WebSocket /ws/{user_id}` - Koneksi real-time

### Kesimpulan

Masalah "room tidak ditemukan" sudah diperbaiki dengan:
1. Error handling yang lebih baik
2. Logging yang lebih detail
3. Validasi yang lebih ketat
4. Feedback yang lebih jelas untuk user

Aplikasi sekarang seharusnya berfungsi dengan baik untuk create dan join room.

