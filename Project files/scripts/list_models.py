
import google.generativeai as genai
import os
import sys
from dotenv import load_dotenv

# Force UTF-8 for stdout
sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("Listing available models:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"Model ID: {m.name}")
