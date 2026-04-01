import requests
import sys
from datetime import datetime, timedelta, timezone

BASE_URL = "http://localhost:8080"
HEADERS = {"Content-Type": "application/json"}

attendamon_payload = {
  "user_id": 1,
  "xp": 321,
  "level": 13,
  "name": "joe's Attendamon",
  "attack": 1,
  "defense": 15,
  "speed": 20,
  "health": 100,
  "colour": "Purple",
  "items": "Beanie" 
}

try:
    requests.put(f"{BASE_URL}/attendamon/1", json=attendamon_payload, headers=HEADERS)
except requests.RequestException as e:
    print(f"Error updating attendamon for user 1: {e}", file=sys.stderr)

attendamon_payload = {
  "user_id": 1,
  "xp": 122,
  "level": 1,
  "name": "leo's Attendamon",
  "attack": 5,
  "defense": 12,
  "speed": 14,
  "health": 100,
  "colour": "Blue",
  "items": "Tophat" 
}

try:
    requests.put(f"{BASE_URL}/attendamon/2", json=attendamon_payload, headers=HEADERS)
except requests.RequestException as e:
    print(f"Error updating attendamon for user 2: {e}", file=sys.stderr)

attendamon_payload = {
  "user_id": 1,
  "xp": 50,
  "level": 1,
  "name": "baz's Attendamon",
  "attack": 8,
  "defense": 10,
  "speed": 12,
  "health": 100,
  "colour": "Red",
  "items": "Scarf" 
}

try:
    requests.put(f"{BASE_URL}/attendamon/3", json=attendamon_payload, headers=HEADERS)
except requests.RequestException as e:
    print(f"Error updating attendamon for user 3: {e}", file=sys.stderr)

attendamon_payload = {
  "user_id": 1,
  "xp": 420,
  "level": 1,
  "name": "oly's Attendamon",
  "attack": 12,
  "defense": 8,
  "speed": 15,
  "health": 100,
  "colour": "Green",
  "items": "Sweater" 
}

try:
    requests.put(f"{BASE_URL}/attendamon/4", json=attendamon_payload, headers=HEADERS)
except requests.RequestException as e:
    print(f"Error updating attendamon for user 4: {e}", file=sys.stderr)
