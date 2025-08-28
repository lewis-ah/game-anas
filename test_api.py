import requests
import json

# Base URL
BASE_URL = "http://localhost:8080"

def test_api():
    print("🧪 Testing API endpoints...")
    
    # Test 1: Register a user
    print("\n1. Testing user registration...")
    register_data = {
        'username': 'testuser1',
        'email': 'test1@example.com',
        'password': 'password123'
    }
    
    response = requests.post(f"{BASE_URL}/register", data=register_data)
    print(f"Register response: {response.status_code} - {response.text}")
    
    # Test 2: Login
    print("\n2. Testing user login...")
    login_data = {
        'username': 'testuser1',
        'password': 'password123'
    }
    
    response = requests.post(f"{BASE_URL}/login", data=login_data)
    print(f"Login response: {response.status_code} - {response.text}")
    
    if response.status_code == 200:
        token = response.json()['access_token']
        headers = {'Authorization': f'Bearer {token}'}
        
        # Test 3: List rooms (should be empty initially)
        print("\n3. Testing list rooms...")
        response = requests.get(f"{BASE_URL}/rooms")
        print(f"List rooms response: {response.status_code} - {response.text}")
        
        # Test 4: Create a room
        print("\n4. Testing room creation...")
        create_room_data = {
            'name': 'Test Room 1',
            'password': 'roompass123',
            'is_vs_computer': False
        }
        
        response = requests.post(f"{BASE_URL}/create-room", data=create_room_data, headers=headers)
        print(f"Create room response: {response.status_code} - {response.text}")
        
        if response.status_code == 200:
            room_id = response.json()['room_id']
            
            # Test 5: List rooms again (should show the created room)
            print("\n5. Testing list rooms after creation...")
            response = requests.get(f"{BASE_URL}/rooms")
            print(f"List rooms response: {response.status_code} - {response.text}")
            
            # Test 6: Register another user
            print("\n6. Testing second user registration...")
            register_data2 = {
                'username': 'testuser2',
                'email': 'test2@example.com',
                'password': 'password123'
            }
            
            response = requests.post(f"{BASE_URL}/register", data=register_data2)
            print(f"Register user2 response: {response.status_code} - {response.text}")
            
            # Test 7: Login second user
            print("\n7. Testing second user login...")
            login_data2 = {
                'username': 'testuser2',
                'password': 'password123'
            }
            
            response = requests.post(f"{BASE_URL}/login", data=login_data2)
            print(f"Login user2 response: {response.status_code} - {response.text}")
            
            if response.status_code == 200:
                token2 = response.json()['access_token']
                headers2 = {'Authorization': f'Bearer {token2}'}
                
                # Test 8: Join room
                print("\n8. Testing room joining...")
                join_room_data = {
                    'room_id': room_id,
                    'password': 'roompass123'
                }
                
                response = requests.post(f"{BASE_URL}/join-room", data=join_room_data, headers=headers2)
                print(f"Join room response: {response.status_code} - {response.text}")
                
                # Test 9: List rooms after joining
                print("\n9. Testing list rooms after joining...")
                response = requests.get(f"{BASE_URL}/rooms")
                print(f"List rooms response: {response.status_code} - {response.text}")
    
    print("\n✅ API testing completed!")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running on http://localhost:8080")
    except Exception as e:
        print(f"❌ Error during testing: {e}")

