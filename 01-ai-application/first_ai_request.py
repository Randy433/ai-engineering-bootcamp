from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

response = client.responses.create(
    model="llama3.2:1b",
    input="Explain what an AI Business Assistant does in exactly two sentences."
)

print(response.output_text)
