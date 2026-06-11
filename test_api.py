import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

print(f"API Key: {api_key[:20]}...")

# Test direct HTTP request
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
    "HTTP-Referer": "https://surebright.app",
    "X-Title": "SureBright Test"
}

data = {
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Say hello"}],
    "temperature": 0.7
}

print("\nSending request to Open Router...")
try:
    response = requests.post(
        "https://openrouter.io/api/v1/chat/completions",
        headers=headers,
        json=data
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
