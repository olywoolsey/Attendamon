# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests",
# ]
# ///

# Command to run:
# uv run script.py

import requests
import sys
from datetime import datetime, timedelta, timezone

BASE_URL = "http://localhost:8080"
HEADERS = {"Content-Type": "application/json"}


    # ---------------------------------------------------------
    # 1. Process rooms.txt and create empty rooms
    # ---------------------------------------------------------
try:
    with open("./rooms.txt", "r") as f:
        for line in f:
            room = line.strip()
            # Skip empty lines (equivalent to [[ -z "$room" ]])
            if not room:
                continue

            payload = {"name": room, "is_active": True}
            
            try:
                response = requests.post(f"{BASE_URL}/rooms/empty", json=payload)
                response.raise_for_status() # Optional: Raise error on bad status
            except requests.RequestException as e:
                print(f"Error posting room '{room}': {e}", file=sys.stderr)
                
except FileNotFoundError:
    print("Warning: rooms.txt not found.", file=sys.stderr)

# ---------------------------------------------------------
# 2. Create the user 'joe'
# ---------------------------------------------------------
user_payload = {"email": "joe", "is_active": True}
try:
    requests.post(f"{BASE_URL}/users/", json=user_payload)
except requests.RequestException as e:
    print(f"Error creating user: {e}", file=sys.stderr)

user_payload = {"email": "leo", "is_active": True}
try:
    requests.post(f"{BASE_URL}/users/", json=user_payload)
except requests.RequestException as e:
    print(f"Error creating user: {e}", file=sys.stderr)

user_payload = {"email": "baz", "is_active": True}
try:
    requests.post(f"{BASE_URL}/users/", json=user_payload)
except requests.RequestException as e:
    print(f"Error creating user: {e}", file=sys.stderr)

user_payload = {"email": "oly", "is_active": True}
try:
    requests.post(f"{BASE_URL}/users/", json=user_payload)
except requests.RequestException as e:
    print(f"Error creating user: {e}", file=sys.stderr)

# ---------------------------------------------------------
# 3. Process bssids.txt and register specific room
# ---------------------------------------------------------
bssid_list = []
try:
    with open("bssids.txt", "r") as f:
        for line in f:
            parts = line.split()
            # Equivalent to awk '{print $1}': take first column if exists
            if parts:
                bssid_list.append(parts[0])
except FileNotFoundError:
    print("Warning: bssids.txt not found.", file=sys.stderr)

# Register the room with the list of BSSIDs
register_payload = {
    "name": "Electrical Engineering Rhodes LT (G.55)",
    "bssids": bssid_list
}

try:
    requests.post(f"{BASE_URL}/rooms/register", json=register_payload)
except requests.RequestException as e:
    print(f"Error registering room G.55: {e}", file=sys.stderr)


target_users = [1, 2, 3, 4]

# Define the date: Feb 8, 2026, UTC
base_date = datetime(2026, 2, 8, tzinfo=timezone.utc)

print("Generating timetable entries...")

for user_id in target_users:
    print(f"  Processing User ID: {user_id}")
    
    # Loop through hours 0 to 23
    for hour in range(24):
        # Calculate start and end times
        start_dt = base_date.replace(hour=hour, minute=0, second=0)
        end_dt = start_dt + timedelta(hours=1)
        
        # Convert to string format: "2026-02-08 13:00:00+00:00"
        payload = {
            "start_time": str(start_dt),
            "end_time": str(end_dt),
            "summary": "COMP",
            "location": "433"
        }

        try:
            resp = requests.post(
                f"{BASE_URL}/users/{user_id}/upload_time", 
                json=payload
            )
            if resp.status_code >= 400:
                print(f"    Failed hour {hour}: {resp.text}", file=sys.stderr)
        except requests.RequestException as e:
            print(f"    Error connecting for user {user_id}: {e}", file=sys.stderr)

