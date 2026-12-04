# Day 3 — Application Structure, Functions and Error Handling

## 1. Separation of Concerns

Separation of concerns means dividing an application into smaller parts, where each part has a specific responsibility.

For example:
- `get_ai_response()` handles communication with the AI.
- `main()` controls the application flow.
- `prompts.py` stores system prompts.
- `config.py` stores application configuration.

This makes applications easier to maintain, test and extend.

## 2. Functions

Functions allow us to organize reusable operations.

```python
def get_ai_response(conversation_history):
    # Communicate with the AI
    return answer
```

- A parameter receives information.
- `return` sends a result back to the caller.
- Functions help reduce repeated code.

## 3. Continuous Conversation

A `while True` loop allows the application to keep accepting user input until a condition stops it.

```python
while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "exit":
        break
```

The `break` statement terminates the loop, while `continue` skips the current iteration and starts another one.

## 4. Conversation History

Conversation history allows an AI application to maintain context across multiple messages during a session.

Ollama expects messages in a list of dictionaries.

```python
conversation_history = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hello! How can I help?"}
]
```

Message roles:
- `system`: Defines the AI's behaviour.
- `user`: Contains the user's message.
- `assistant`: Contains the AI's response.

Each new message is appended to the conversation history.

## 5. Error Handling

Error handling prevents unexpected failures from crashing an application.

Python uses `try` and `except` to handle exceptions.

```python
try:
    response = requests.post(url, json=data, timeout=300)
    response.raise_for_status()

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.Timeout:
    print("Request timed out")

except Exception as error:
    print(f"Unexpected error: {error}")
```

Important concepts:
- `try`: Contains code that might fail.
- `except`: Handles an exception.
- `raise_for_status()`: Raises an HTTP error for unsuccessful HTTP responses.
- `Exception`: General exception class for unexpected errors.

Failed user messages should not remain in conversation history as though the AI successfully processed them.

## 6. Modular Programming and Imports

Modular programming means organizing code into separate Python files based on their responsibilities.

Project structure:

```text
01-ai-application/
├── business_assistant.py
├── business_assistant_requests.py
├── prompts.py
└── config.py
```

Example:

```python
import prompts
import config

system_prompt = prompts.system_prompt
url = config.url
model = config.model
```

Python imports allow one module to access variables and functions defined in another module.

## 7. Testing

The AI Business Assistant was tested against six scenarios:

1. Normal question — passed.
2. Follow-up question and context retention — passed.
3. Empty input — passed.
4. Uppercase EXIT command — passed.
5. Ollama unavailable — passed.
6. Invalid model name — passed.

## Day 3 Summary

Today, I improved the structure and reliability of my AI Business Assistant.

I learned how to:
- Organize an application using reusable functions.
- Maintain conversation history.
- Use message roles in an AI conversation.
- Handle API and connection errors.
- Separate prompts and configuration into modules.
- Test application behaviour under different conditions.

**Key takeaway:** Building an AI application involves more than connecting to an LLM. Good application structure, context management, error handling and testing are equally important.