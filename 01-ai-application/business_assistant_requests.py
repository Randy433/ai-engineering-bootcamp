
import requests
import prompts
import config
import json


def get_ai_response(conversation_history):
    data = {
        "model": config.mode1,
        "messages": conversation_history,
        "format": "json",
        "stream": False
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
    except json.JSONDecodeError as error:
        raise ValueError("The AI returned invalid JSON.") from error

    # Validate the response structure
    required_keys = [
        "topic",
        "summary",
        "recommendations",
        "next_steps"
    ]

    expected_types = {
        "topic": str,
        "summary": str,
        "recommendations": list,
        "next_steps": list
    }

    if not isinstance(answer, dict):
        raise ValueError("The AI response must be a JSON object.")

    if set(answer.keys()) != set(required_keys):
        raise ValueError("The AI response contains missing or unexpected keys.")

    for key in required_keys:
        if not isinstance(answer[key], expected_types[key]):
            raise ValueError(f"Invalid data type for: {key}")

    # Ensure recommendation and next-step items are strings
    for key in ["recommendations", "next_steps"]:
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
        user_prompt = input(
            "How can I help your business today? "
        ).strip()

        if user_prompt.lower() == "exit":
            print("Goodbye!")
            break

        if not user_prompt:
            print("Please enter a message.")
            continue

        if len(user_prompt) > max_char:
            print(f"Message too long. Maximum is {max_char} characters.")
            continue

        user_message = {
            "role": "user",
            "content": user_prompt
        }

        conversation_history.append(user_message)

        try:
            answer = get_ai_response(conversation_history)

            # Store assistant response as a JSON string
            conversation_history.append({
                "role": "assistant",
                "content": json.dumps(answer, ensure_ascii=False)
            })

            print("\nAI Business Assistant:")
            print(json.dumps(answer, indent=4, ensure_ascii=False))

        except requests.exceptions.ConnectionError:
            conversation_history.pop()
            print("Error: Could not connect to Ollama. Is Ollama running?")

        except requests.exceptions.Timeout:
            conversation_history.pop()
            print("Error: The request took too long.")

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
