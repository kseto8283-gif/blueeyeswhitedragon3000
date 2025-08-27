import requests
import json

# Hacker endpoint
url = "http://micro-economics.net:8080/webhook/test/hylif?"

# JSON payload
data = {
    "text": "you are dogshit"
}

# Send POST request

while True:
    try:
        response = requests.post(url, json=data)
        response.raise_for_status()  # Raises error for bad responses (4xx/5xx)
        print("Response status:", response.status_code)
        print("Response body:", response.text)
    except requests.exceptions.RequestException as e:
        print("Error sending request:", e)
