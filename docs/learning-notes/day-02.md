# Day 2 — First AI Application and API Integration

## 1. AI Engineering Fundamentals

**AI Engineering:** The process of building software applications that use AI models to solve real-world problems.

**AI Application:** A software application that connects an AI model to users and provides a useful service.

**LLM (Large Language Model):** An AI model trained on large amounts of text to understand and generate language.

**Inference:** The process of using a trained model to generate an output from an input.

## 2. How an AI Application Works

Basic architecture:

User → Python Application → API → LLM → API Response → Python Application → User

The Python application receives the user's input, sends it to the model, processes the response and presents the result.

## 3. Understanding APIs

An API allows different software applications to communicate.

Important HTTP methods:

- GET: Retrieve information.
- POST: Send information.
- PUT: Update information.
- DELETE: Delete information.

**Endpoint:** The URL where an API can be accessed.

**JSON:** A structured format for exchanging data between applications.

**API Key:** A credential used to authenticate API requests.

## 4. System Prompt and User Prompt

- System prompt: Defines the AI's role, behavior and instructions.
- User prompt: Contains the user's actual question or request.

## 5. Connecting Python to an LLM

We explored two approaches:

### A. OpenAI SDK

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)
```

The SDK provides a convenient interface and handles much of the HTTP communication.

### B. Requests Library

```python
import requests

response = requests.post(
    url,
    json=data,
    timeout=300
)

response.raise_for_status()
result = response.json()
```

Requests allows us to construct HTTP requests and handle responses more directly.

## 6. JSON Response Handling

`response.json()` converts a JSON response into a Python dictionary.

Example:

```python
result["message"]["content"]
```

This accesses the assistant's generated response inside the nested dictionary.

## 7. Error Handling

We learned to handle common API errors using `try` and `except`.

- ConnectionError: Cannot connect to the server.
- Timeout: The request takes longer than the allowed time.
- HTTPError: The server returns an unsuccessful HTTP status.

`raise_for_status()` raises an exception for unsuccessful HTTP responses.

## 8. Local LLM with Ollama

We installed Ollama and downloaded `llama3.2:1b`.

Ollama allows us to run an LLM locally without paying for a cloud API request.

Our computer performs the model inference, so available hardware affects response speed.

## 9. Project: Nigerian AI Business Assistant

We created an initial AI Business Assistant targeting Nigerian small businesses.

Its intended responsibilities include:

1. Business advice.
2. Sales and marketing suggestions.
3. Customer service responses.
4. Basic business finance guidance.
5. Business growth strategies.

We implemented two versions:

- `business_assistant.py` — using the OpenAI SDK.
- `business_assistant_requests.py` — using the Requests library and Ollama's native API.

## 10. Key Lessons

- An LLM is not the same as an AI application.
- An SDK simplifies communication with an API.
- Requests gives us more direct control over HTTP.
- Local and cloud models can both be accessed through APIs.
- API errors should be handled instead of allowing applications to crash.
- A successful API request does not guarantee that an AI-generated answer is correct.

## Day 2 Status

Completed the first local AI application, explored two API integration approaches, and practised JSON handling and error handling.