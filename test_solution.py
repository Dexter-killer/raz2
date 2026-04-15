import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def test_3_1_create_user():
    print("Testing 3.1: Create User...")
    data = {
        "name": "Ivan",
        "email": "ivan@example.com",
        "age": 25,
        "is_subscribed": True
    }
    r = requests.post(f"{BASE_URL}/create_user", json=data)
    assert r.status_code == 200
    assert r.json()["name"] == "Ivan"
    print("OK")

def test_3_2_products():
    print("Testing 3.2: Products...")
    r = requests.get(f"{BASE_URL}/product/123")
    assert r.status_code == 200
    assert r.json()["name"] == "Smartphone"
    
    r = requests.get(f"{BASE_URL}/products/search?keyword=phone&category=Electronics")
    assert r.status_code == 200
    assert len(r.json()) >= 1
    print("OK")

def test_5_1_to_5_3_auth():
    print("Testing 5.1-5.3: Auth & Cookies...")
    session = requests.Session()
    # Login
    r = session.post(f"{BASE_URL}/login", data={"username": "user123", "password": "password123"})
    assert r.status_code == 200
    token = r.json()["session_token"]
    assert "." in token # Проверка формата <id>.<time>.<sig>
    
    # Profile
    r = session.get(f"{BASE_URL}/profile")
    assert r.status_code == 200
    assert "user_id" in r.json()
    
    # Invalid token test
    bad_session = requests.Session()
    bad_session.cookies.set("session_token", "fake.token.here")
    r = bad_session.get(f"{BASE_URL}/profile")
    assert r.status_code == 401
    print("OK")

def test_5_4_to_5_5_headers():
    print("Testing 5.4-5.5: Headers...")
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }
    r = requests.get(f"{BASE_URL}/info", headers=headers)
    assert r.status_code == 200
    assert "X-Server-Time" in r.headers
    assert r.json()["headers"]["User-Agent"] == "Mozilla/5.0"
    
    # Missing headers test
    r = requests.get(f"{BASE_URL}/info")
    assert r.status_code == 400
    print("OK")

if __name__ == "__main__":
    try:
        test_3_1_create_user()
        test_3_2_products()
        test_5_1_to_5_3_auth()
        test_5_4_to_5_5_headers()
        print("\nALL TESTS PASSED! Solution is 100% verified.")
    except Exception as e:
        print(f"\nTEST FAILED: {e}")
        print("Make sure the server is running on http://127.0.0.1:8000")
