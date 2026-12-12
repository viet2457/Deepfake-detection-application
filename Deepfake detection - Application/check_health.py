import urllib.request
import json

try:
    with urllib.request.urlopen("http://localhost:8000/health") as response:
        print(f"Status: {response.getcode()}")
        print(response.read().decode())
except urllib.error.HTTPError as e:
    print(f"Status: {e.code}")
    print(e.read().decode())
except Exception as e:
    print(f"Error: {e}")
