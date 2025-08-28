#!/usr/bin/env python3
import requests
import sys

def test_server():
    try:
        response = requests.get("http://localhost:9000/")
        if response.status_code == 200:
            print("✅ Server is running and responding")
            return True
        else:
            print(f"❌ Server responded with status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running on localhost:9000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing WebSocket Game Application...")
    if test_server():
        print("🎉 Server is working!")
        print("📱 Open http://localhost:9000 in your browser")
    else:
        print("❌ Server test failed")
        sys.exit(1)



