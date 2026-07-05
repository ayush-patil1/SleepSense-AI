import requests
import json
import uuid

BASE_URL = "http://localhost:8000/api"

# 1. Register
email = f"test_{uuid.uuid4()}@example.com"
register_data = {
    "name": "Test User",
    "email": email,
    "password": "password123",
    "age": 30
}
print(f"Registering user {email}...")
r = requests.post(f"{BASE_URL}/register", json=register_data)
print("Register:", r.status_code, r.text)

if r.status_code == 200:
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # 2. History
    print("\nFetching history...")
    r_hist = requests.get(f"{BASE_URL}/history", headers=headers)
    print("History:", r_hist.status_code, r_hist.text[:100])
    
    # 3. Analyze
    print("\nRunning analyze...")
    data = {
        "demographics": {"age": 30, "gender": 1, "occupation": 0},
        "biometrics": {"work_hours": 8, "sleep_duration": 7, "sleep_latency": 20, "wake_count": 1, "bedtime_num": 1380, "waketime_num": 420, "stress_level_num": 1},
        "smartwatch": {"has_smartwatch": False},
        "text_message": "I am feeling okay today",
        "metadata": {"dataSource": "manual"}
    }
    r_anal = requests.post(f"{BASE_URL}/analyze", data={"data": json.dumps(data)}, headers=headers)
    print("Analyze:", r_anal.status_code, r_anal.text[:200])

    # 4. Fitbit Connect URL
    print("\nFetching Fitbit Auth URL...")
    r_fitbit = requests.get(f"{BASE_URL}/auth/fitbit/connect", headers=headers)
    print("Fitbit Connect:", r_fitbit.status_code, r_fitbit.text)
    
    # 5. Fitbit Status
    print("\nFetching Fitbit Status...")
    r_fitbit_stat = requests.get(f"{BASE_URL}/auth/fitbit/status", headers=headers)
    print("Fitbit Status:", r_fitbit_stat.status_code, r_fitbit_stat.text)

    # 6. Fitbit Sleep
    print("\nFetching Fitbit Sleep...")
    r_fitbit_sleep = requests.get(f"{BASE_URL}/fitbit/sleep/2023-01-01", headers=headers)
    print("Fitbit Sleep:", r_fitbit_sleep.status_code, r_fitbit_sleep.text)

