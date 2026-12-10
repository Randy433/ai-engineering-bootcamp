import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key or api_key == "your_api_key_here":
    print("API key is not found or still a placeholder")
else:
    print("API key loaded successfully. Value hidden.")
