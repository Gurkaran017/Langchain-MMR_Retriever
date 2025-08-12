import os
from dotenv import load_dotenv

# Load from .env file (optional but recommended)
load_dotenv()

# Google Gemini API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

