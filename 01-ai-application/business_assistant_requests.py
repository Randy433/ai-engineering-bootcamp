
import requests
import prompts
import config
import json

response_data = {
    "type": "object",
    "properties": {
        "topic": {"type": "string"},
        "summary": {"type": "string"},
        "recommendations": {
            "type": "array",
            "items": {"type": "string"}
        },
        "next_steps": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": [
        "topic",
        "summary",
        "recommendations",
        "next_steps"
    ],
    "additionalProperties": False
}


def get_ai_response(conversation_history):
    data = {
        "model": config.mode1,
        "messages": conversation_history,
        "format": response_data,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_predict": 300
        }
    }

    response = requests.post(
        config.url,
        json=data,
        timeout=300
    )

    response.raise_for_status()
    result = response.json()

    try:
        answer = json.loads(result["message"]["content"])
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise ValueError("The AI returned an invalid response.") from error

    return validate_ai_response(answer)


def validate_ai_response(answer):
    required_keys = {
            "topic",
            "summary",
            "recommendations",
            "next_steps"
        }

    if not isinstance(answer, dict):
        raise ValueError("The AI response must be a JSON object.")
    
    if set(answer.keys()) != required_keys:
            raise ValueError("The AI response contains missing or unexpected keys.")
    
    if not isinstance(answer["topic"], str):
        raise ValueError("topic must be a string.")
    
    if not isinstance(answer["summary"], str):
        raise ValueError("summary must be a string.")
    
    for key in ["recommendations", "next_steps"]:
        if not isinstance(answer[key], list):
            raise ValueError(f"{key} must be a list.")
    
        if not all(isinstance(item, str) for item in answer[key]):
            raise ValueError(f"Every item in {key} must be a string.")

    return answer

    




















    
def main():
    conversation_history = [
        {
            "role": "system",
            "content": prompts.system_prompt
        }
    ]

    max_char = 1000
    while True:
        user_prompt = input("How can I help your business today? ").strip()
        if user_prompt.lower() == "exit":
            print("Goodbye!")
            break

        if not user_prompt:
            print("Please enter a message.")
            continue

        if len(user_prompt) > max_char:
            print(f"Message too long. Maximum is {max_char} characters.")
            continue

        conversation_history.append({
            "role": "user",
            "content": user_prompt
        })

        try:
            answer = get_ai_response(conversation_history)
            conversation_history.append({
                "role": "assistant",
                "content": json.dumps(answer, ensure_ascii=False)
            })

            print("\nAI Business Assistant:")
            print(json.dumps(answer, indent=4, ensure_ascii=False))

        except requests.exceptions.Timeout:
            conversation_history.pop()
            print("Error: The AI request timed out. Try a shorter question.")

        except requests.exceptions.ConnectionError:
            conversation_history.pop()
            print("Error: Could not connect to Ollama. Is it running?")

        except requests.exceptions.HTTPError as error:
            conversation_history.pop()
            print(f"HTTP Error: {error}")
            print(f"Details: {error.response.text}")

        except requests.exceptions.RequestException as error:
            conversation_history.pop()
            print(f"Request failed: {error}")

        except ValueError as error:
            conversation_history.pop()
            print(f"Invalid AI response: {error}")

        except Exception as error:
            conversation_history.pop()
            print(f"Unexpected error: {error}")

    
if __name__ == "__main__":
    main()
