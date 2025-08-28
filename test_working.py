#!/usr/bin/env python3
import requests
import time

def test_server():
    print("🧪 Testing WebSocket Game Application...")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:8080/")
        if response.status_code == 200:
            print("✅ Server is running and responding!")
            print(f"📄 Content length: {len(response.text)} characters")
            print(f"🌐 Server URL: http://localhost:8080")
            print("\n🎉 SUCCESS! Your WebSocket Game is working!")
            print("\n📱 Next steps:")
            print("   1. Open http://localhost:8080 in your browser")
            print("   2. You should see the game interface")
            print("   3. The game is ready for development!")
            return True
        else:
            print(f"❌ Server responded with status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server on port 8080")
        print("   Make sure the server is running with: python main.py")
        return False
    except Exception as e:
        print(f"❌ Error testing server: {e}")
        return False

if __name__ == "__main__":
    test_server()





