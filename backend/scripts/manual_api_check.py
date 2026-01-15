#!/usr/bin/env python3
"""
Manual API check script (moved out of pytest discovery).
"""
import json

import requests

BASE_URL = "http://localhost:10000"


def run_health():
    try:
        response = requests.get(f"{BASE_URL}/health")
    except requests.exceptions.RequestException:
        print("Server not running on localhost:10000")
        return
    print(f"Status: {response.status_code}")
    print(response.json())


def run_register():
    data = {"email": "test@example.com", "password": "test123456", "role": "student"}
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=data)
    except requests.exceptions.RequestException:
        print("Server not running on localhost:10000")
        return
    print(response.status_code, response.text)


if __name__ == "__main__":
    run_health()
    run_register()
