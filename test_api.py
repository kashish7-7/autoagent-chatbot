import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key loaded: {api_key}")
print(f"Key starts with 'sk-': {api_key.startswith('sk-') if api_key else 'No key found'}")
print(f"Key length: {len(api_key) if api_key else 0}")
