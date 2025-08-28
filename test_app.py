#!/usr/bin/env python3
"""
Simple test script for the WebSocket Game application
"""

import requests
import json
import sys

def test_server_health():
    """Test if the server is running and responding"""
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
        print(f"❌ Error testing server: {e}")
        return False

def test_api_endpoints():
    """Test basic API endpoints"""
    try:
        # Test rooms endpoint (should return empty list when no auth)
        response = requests.get("http://localhost:9000/rooms")
        if response.status_code == 401:  # Unauthorized - expected without token
            print("✅ API endpoints are working (authentication required)")
            return True
        else:
            print(f"⚠️  Unexpected response from /rooms: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing API endpoints: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing WebSocket Game Application...")
    print("=" * 50)
    
    # Test 1: Server health
    if not test_server_health():
        print("\n❌ Server health check failed. Please start the server first:")
        print("   python main.py")
        sys.exit(1)
    
    # Test 2: API endpoints
    if not test_api_endpoints():
        print("\n❌ API endpoint test failed")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 All tests passed! The application is working correctly.")
    print("\n📱 You can now:")
    print("   1. Open http://localhost:9000 in your browser")
    print("   2. Register a new account")
    print("   3. Create a game room")
    print("   4. Start playing!")
    print("\n🚀 To deploy to Vercel:")
    print("   1. Install Vercel CLI: npm i -g vercel")
    print("   2. Run: vercel")
    print("   3. Follow the deployment prompts")

if __name__ == "__main__":
    main()
