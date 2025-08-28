from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException, Depends, status, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
import json
import uuid
import asyncio
from typing import Dict, List, Optional
from datetime import datetime, timedelta, timezone
import jwt
from passlib.context import CryptContext
from sqlalchemy import create_engine, Column, String, Integer, Boolean, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from sqlalchemy.sql import text
import os

# Security
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Database setup
DATABASE_URL = "sqlite:///./game.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database models
class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Room(Base):
    __tablename__ = "rooms"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    password = Column(String)
    max_players = Column(Integer, default=2)
    current_players = Column(Integer, default=0)
    is_vs_computer = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    created_by = Column(String)

class GameSession(Base):
    __tablename__ = "game_sessions"
    
    id = Column(String, primary_key=True, index=True)
    room_id = Column(String)
    player1_id = Column(String)
    player2_id = Column(String, nullable=True)
    game_state = Column(String)  # JSON string
    current_turn = Column(String)
    winner = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

# Create tables
def init_db():
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Database initialized successfully")
    except Exception as e:
        print(f"⚠️ Database initialization warning: {e}")
        print("Continuing without database...")

app = FastAPI(title="WebSocket Game", version="1.0.0")

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    print("✅ Database initialized successfully")
    print("🎮 Tic Tac Toe Game Server is ready!")
    print("📍 Access the game at: http://localhost:8080")
    print("=" * 50)
    yield
    # Shutdown
    print("🛑 Server shutting down...")

app = FastAPI(title="WebSocket Game", version="1.0.0", lifespan=lifespan)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.room_connections: Dict[str, List[str]] = {}
        self.user_rooms: Dict[str, str] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str):
        await websocket.accept()
        self.active_connections[user_id] = websocket
    
    def disconnect(self, user_id: str):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
        if user_id in self.user_rooms:
            room_id = self.user_rooms[user_id]
            if room_id in self.room_connections:
                if user_id in self.room_connections[room_id]:
                    self.room_connections[room_id].remove(user_id)
            del self.user_rooms[user_id]
    
    async def send_personal_message(self, message: str, user_id: str):
        if user_id in self.active_connections:
            await self.active_connections[user_id].send_text(message)
    
    async def broadcast_to_room(self, message: str, room_id: str, exclude_user: str = None):
        if room_id in self.room_connections:
            for user_id in self.room_connections[room_id]:
                if user_id != exclude_user:
                    await self.send_personal_message(message, user_id)

manager = ConnectionManager()

# Utility functions
def get_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return None

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Authentication dependency
security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return payload

# API endpoints
@app.post("/register")
async def register(username: str = Form(...), email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    db_user = db.query(User).filter(User.email == email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(password)
    user_id = str(uuid.uuid4())
    
    db_user = User(
        id=user_id,
        username=username,
        email=email,
        hashed_password=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return {"message": "User created successfully", "user_id": user_id}

@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user.id, "username": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/create-room")
async def create_room(
    name: str = Form(...), 
    password: str = Form(...), 
    is_vs_computer: bool = Form(False),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        room_id = str(uuid.uuid4())
        print(f"Creating room: {name} with ID: {room_id}")
        
        db_room = Room(
            id=room_id,
            name=name,
            password=password,
            max_players=2,
            current_players=1,
            is_vs_computer=is_vs_computer,
            created_by=current_user["sub"]
        )
        
        db.add(db_room)
        db.commit()
        print(f"Room created successfully: {room_id}")
        
        # Create game session
        game_session = GameSession(
            id=str(uuid.uuid4()),
            room_id=room_id,
            player1_id=current_user["sub"],
            game_state=json.dumps({"board": [["", "", ""], ["", "", ""], ["", "", ""]], "moves": []}),
            current_turn=current_user["sub"]
        )
        
        db.add(game_session)
        db.commit()
        print(f"Game session created for room: {room_id}")
        
        return {"room_id": room_id, "message": "Room created successfully"}
    except Exception as e:
        print(f"Error creating room: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/join-room")
async def join_room(
    room_id: str = Form(...),
    password: str = Form(...),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        print(f"Attempting to join room: {room_id}")
        room = db.query(Room).filter(Room.id == room_id).first()
        
        if not room:
            print(f"Room {room_id} not found")
            raise HTTPException(status_code=404, detail="Room not found")
        
        print(f"Room found: {room.name}, checking password...")
        if room.password != password:
            print(f"Incorrect password for room {room_id}")
            raise HTTPException(status_code=400, detail="Incorrect password")
        
        print(f"Room current players: {room.current_players}/{room.max_players}")
        if room.current_players >= room.max_players:
            print(f"Room {room_id} is full")
            raise HTTPException(status_code=400, detail="Room is full")
        
        # Update room
        room.current_players += 1
        db.commit()
        print(f"Updated room players count to {room.current_players}")
        
        # Update game session
        game_session = db.query(GameSession).filter(GameSession.room_id == room_id).first()
        if game_session:
            game_session.player2_id = current_user["sub"]
            db.commit()
            print(f"Updated game session with player2: {current_user['sub']}")
        
        return {"message": "Joined room successfully"}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error joining room: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/rooms")
async def list_rooms(db: Session = Depends(get_db)):
    try:
        rooms = db.query(Room).all()
        print(f"Found {len(rooms)} rooms in database")
        return [
            {
                "id": room.id,
                "name": room.name,
                "current_players": room.current_players,
                "max_players": room.max_players,
                "is_vs_computer": room.is_vs_computer,
                "created_at": room.created_at
            }
            for room in rooms
        ]
    except Exception as e:
        print(f"Error fetching rooms: {e}")
        return []

# WebSocket endpoint
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    await manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message["type"] == "join_room":
                room_id = message["room_id"]
                if room_id not in manager.room_connections:
                    manager.room_connections[room_id] = []
                manager.room_connections[room_id].append(user_id)
                manager.user_rooms[user_id] = room_id
                
                # Notify other players
                await manager.broadcast_to_room(
                    json.dumps({
                        "type": "player_joined",
                        "user_id": user_id,
                        "message": f"Player {user_id} joined the room"
                    }),
                    room_id,
                    user_id
                )
            
            elif message["type"] == "game_move":
                room_id = message["room_id"]
                row = message["row"]
                col = message["col"]
                
                # Process game move
                await manager.broadcast_to_room(
                    json.dumps({
                        "type": "game_move",
                        "user_id": user_id,
                        "row": row,
                        "col": col
                    }),
                    room_id
                )
            
            elif message["type"] == "chat":
                room_id = message["room_id"]
                text = message["text"]
                
                await manager.broadcast_to_room(
                    json.dumps({
                        "type": "chat",
                        "user_id": user_id,
                        "text": text
                    }),
                    room_id
                )
    
    except WebSocketDisconnect:
        manager.disconnect(user_id)

@app.get("/", response_class=HTMLResponse)
async def get_game_page():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Tic Tac Toe Game Server...")
    print("📱 Server will be available at: http://localhost:8080")
    print("🌐 Open your browser and navigate to: http://localhost:8080")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8080)
