
import requests

# Ollama API endpoint
url = "http://localhost:11434/api/chat"

# Define the assistant's role
system_prompt = """
You are an AI Business Assistant designed
to help small business owners in Nigeria.

Provide practical business advice.
Use simple and professional English.
Use Nigerian Naira when discussing money.
"""

# Collect the user's question
user_prompt = input("How can I help your business today? ")

# Prepare the request data
data = {
    "model": "llama3.2:1b",
    "messages": [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ],
    "stream": False
}

try:
    response = requests.post(url, json=data, timeout=300)
    response.raise_for_status()

    # Convert the JSON response into a dictionary
    result = response.json()

    # Display the AI response
    print("\nAI Business Assistant:")
    print(result["message"]["content"])
    
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to Ollama. Is Ollama running?")

except requests.exceptions.Timeout:
    print("Error: The request took too long.")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error: {error}")
