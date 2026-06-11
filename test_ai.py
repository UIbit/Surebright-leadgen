import google.generativeai as genai
from dotenv import load_dotenv
import os

print("Starting...")

# Load variables from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: GEMINI_API_KEY not found in .env file")
    exit()

print("API Key Loaded")

# Configure Gemini
genai.configure(api_key=api_key)

print("Creating Model...")

model = genai.GenerativeModel("gemini-2.5-flash")

print("Sending Request...")

response = model.generate_content(
    "Tell me about Nike in 3 sentences."
)

print("\n===== RESPONSE =====\n")
print(response.text)