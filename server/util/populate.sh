#!/bin/bash

while IFS= read -r room || [[ -n "$room" ]]; do
  # Skip empty lines
  [[ -z "$room" ]] && continue

  curl -X POST "http://localhost:8080/rooms/empty" \
       -H "Content-Type: application/json" \
       -d "{\"name\": \"$room\", \"is_active\": true}"
done < rooms.txt


# curl -X POST "http://localhost:8080/users/" \
#      -H "Content-Type: application/json" \
#      -d '{"email": "joe", "is_active": true}'

# # Read lines, wrap in quotes, join with commas
# BSSID_LIST=$(awk '{printf "\"%s\",", $1}' bssids.txt | sed 's/,$//')

# curl -X POST "http://localhost:8080/rooms/register" \
#      -H "Content-Type: application/json" \
#      -d "{
#   \"name\": \"Electrical Engineering Rhodes LT (G.55)\",
#   \"bssids\": [$BSSID_LIST]
# }"

BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/205Bragg.csv | sed 's/,$//')

curl -X POST "http://localhost:8080/rooms/register" \
     -H "Content-Type: application/json" \
     -d "{
  \"name\": \"William Bragg Computing UG teaching lab (2.05)\",
  \"bssids\": [$BSSID_LIST]
}"

BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/Atrium.csv | sed 's/,$//')

curl -X POST "http://localhost:8080/rooms/register" \
     -H "Content-Type: application/json" \
     -d "{
  \"name\": \"Atrium\",
  \"bssids\": [$BSSID_LIST]
}"

# BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/Bragg207_1770542444408.csv | sed 's/,$//')

# curl -X POST "http://localhost:8080/rooms/register" \
#      -H "Content-Type: application/json" \
#      -d "{
#   \"name\": \"William Bragg Flexible Physical Computing (2.07)\",
#   \"bssids\": [$BSSID_LIST]
# }"

BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/Bragg215_1770542629160.csv | sed 's/,$//')

curl -X POST "http://localhost:8080/rooms/register" \
     -H "Content-Type: application/json" \
     -d "{
  \"name\": \"William Bragg 24 hour teaching lab (2.15)\",
  \"bssids\": [$BSSID_LIST]
}"

BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/Bragg224_1770542586017.csv | sed 's/,$//')

curl -X POST "http://localhost:8080/rooms/register" \
     -H "Content-Type: application/json" \
     -d "{
  \"name\": \"William Bragg (2.24)\",
  \"bssids\": [$BSSID_LIST]
}"

BSSID_LIST=$(awk '{printf "\"%s\",", $1}' ../../location_parsing/processed_data/Bragg237_1770542524820.csv | sed 's/,$//')

curl -X POST "http://localhost:8080/rooms/register" \
     -H "Content-Type: application/json" \
     -d "{
  \"name\": \"William Bragg LT (2.37)\",
  \"bssids\": [$BSSID_LIST]
}"