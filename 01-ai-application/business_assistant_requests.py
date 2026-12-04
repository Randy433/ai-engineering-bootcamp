import requests
import prompts
import config



def get_ai_response(conversation_history):
    data = {
        "model": config.model1,
        "messages": conversation_history,
        "stream": False
    }

    respone = requests.post(config.url, json=data, timeout=300)
    respone.raise_for_status()

    result = respone.json()
    return result['message']['content']
    

def main():
    conversation_history = [{"role": "system", "content": prompts.system_prompt}]
    while True:
        user_prompt = input("How can I help your business today? ").strip()
        if user_prompt.lower() == "exit":
            print("Goodbye!")
            break

        if not user_prompt:
            print("Please enter a message. ")
            continue

        user_message = {"role": "user", "content": user_prompt}
        conversation_history.append(user_message)

        try:    
            answer = get_ai_response(conversation_history)
            conversation_history.append({"role": "assistant", "content": answer})

            print("\nAI Business Assistant:")
            print(answer)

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

        except Exception as error:
            conversation_history.pop()
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()

