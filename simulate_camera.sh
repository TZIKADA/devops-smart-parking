#!/usr/bin/env bash
# Simulates an IoT camera sending a license plate to the API. Usage: ./simulate_camera.sh [NCC-1701]
PLATE="${1:-SHIP-$((RANDOM % 900 + 100))}"
curl -s -X POST http://localhost:8080/api/entry \
  -H "Content-Type: application/json" \
  -d "{\"plate\": \"$PLATE\"}"
echo
