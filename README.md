# 🎮 WebSocket Game

A real-time multiplayer game built with Python FastAPI, WebSockets, and modern web technologies.

## ✨ Features

- **🔐 User Authentication**: Secure registration and login system with JWT tokens
- **🏠 Room Management**: Create password-protected game rooms
- **👥 Multiplayer Support**: 2-player games with real-time WebSocket communication
- **🤖 vs Computer Mode**: Play against AI when no second player is available
- **💬 Real-time Chat**: In-game chat system for players
- **🎯 Tic-Tac-Toe Game**: Classic game with modern UI
- **📱 Responsive Design**: Beautiful, mobile-friendly interface
- **🗄️ Database Storage**: SQLite database for user and game data
- **☁️ Vercel Ready**: Easy deployment to Vercel platform

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd game-anas
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8000`

### Deployment to Vercel

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Deploy to Vercel**
   ```bash
   vercel
   ```

3. **Follow the prompts** to configure your deployment

## 🏗️ Architecture

### Backend (Python + FastAPI)
- **FastAPI**: Modern, fast web framework
- **WebSockets**: Real-time bidirectional communication
- **SQLAlchemy**: Database ORM with SQLite
- **JWT**: Secure authentication system
- **Pydantic**: Data validation and serialization

### Frontend (HTML + JavaScript)
- **Vanilla JavaScript**: No framework dependencies
- **WebSocket API**: Real-time game updates
- **Modern CSS**: Responsive design with gradients and animations
- **ES6 Classes**: Object-oriented game client

### Database Schema
- **Users**: User accounts with authentication
- **Rooms**: Game rooms with passwords and player limits
- **Game Sessions**: Active game states and player information

## 🎮 How to Play

1. **Register/Login**: Create an account or sign in
2. **Create Room**: Set room name, password, and choose vs Computer mode
3. **Join Room**: Enter room ID and password to join existing games
4. **Play**: Take turns placing X's and O's on the 3x3 grid
5. **Chat**: Communicate with other players in real-time
6. **Win**: Get three in a row to win the game!

## 🔧 Configuration

### Environment Variables
- `SECRET_KEY`: JWT secret key (change in production)
- `DATABASE_URL`: Database connection string
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

### Database
The application uses SQLite by default. For production, consider:
- PostgreSQL for better performance
- MySQL for compatibility
- Cloud databases (AWS RDS, Google Cloud SQL)

## 📱 Features in Detail

### Room Management
- **Password Protection**: Each room has a unique password
- **Player Limits**: Maximum 2 players per room
- **vs Computer Mode**: Automatic second player when enabled
- **Room Listing**: View all available rooms

### Game Logic
- **Turn-based**: Players take alternating turns
- **Win Detection**: Automatic winner detection
- **Draw Detection**: Game ends in draw when board is full
- **Real-time Updates**: Instant game state synchronization

### Security Features
- **Password Hashing**: Bcrypt encryption for user passwords
- **JWT Tokens**: Secure authentication without storing sessions
- **Input Validation**: Server-side validation of all inputs
- **CORS Protection**: Cross-origin request security

## 🚀 Deployment Options

### Vercel (Recommended)
- **Serverless**: Automatic scaling
- **Global CDN**: Fast worldwide access
- **Easy Setup**: Simple deployment process
- **Free Tier**: Generous free hosting

### Other Platforms
- **Heroku**: Traditional hosting with dynos
- **Railway**: Modern container-based hosting
- **DigitalOcean**: VPS hosting for full control
- **AWS/GCP**: Enterprise cloud solutions

## 🐛 Troubleshooting

### Common Issues

1. **WebSocket Connection Failed**
   - Check if the server is running
   - Verify WebSocket endpoint URL
   - Check browser console for errors

2. **Database Errors**
   - Ensure SQLite is installed
   - Check file permissions for database file
   - Verify database schema creation

3. **Authentication Issues**
   - Clear browser storage
   - Check JWT token expiration
   - Verify user credentials

### Debug Mode
Enable debug logging by setting environment variable:
```bash
export DEBUG=1
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- FastAPI team for the excellent web framework
- WebSocket API for real-time communication
- Modern CSS for beautiful styling
- Vercel for easy deployment platform

## 📞 Support

If you encounter any issues or have questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

---

**Happy Gaming! 🎮✨**



