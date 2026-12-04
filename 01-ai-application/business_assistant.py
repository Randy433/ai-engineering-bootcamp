from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)



system_prompt = """
You are an AI Business Assistant designed to help
small business owners in Nigeria.

Your responsibilities include:
1. Providing practical business advice.
2. Helping users improve sales and marketing.
3. Drafting professional customer service responses.
4. Helping users understand basic business finances.
5. Suggesting realistic business growth strategies.

Guidelines:
- Use simple, clear and professional English.
- Understand the Nigerian business environment.
- Use Nigerian Naira (₦) when discussing money.
- Give practical recommendations for small businesses.
- Do not invent statistics, prices or business facts.
- Ask clarifying questions when necessary.
"""

user_prompt = input("How may I help youb today? ")

response = client.chat.completions.create(
    model="llama3.2:1b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ],
    temperature=0.3
)

print("\nAI Business Assistant:")
print(response.choices[0].message.content)



