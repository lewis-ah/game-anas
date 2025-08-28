from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
import uuid
from typing import Dict, List

app = FastAPI(title="WebSocket Game", version="1.0.0")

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

# Simple in-memory storage
rooms = {}
users = {}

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

# Simple endpoints
@app.get("/")
async def get_game_page():
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "WebSocket Game is running!"}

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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)



