import requests
import config
import prompts
import json


def generate_ai_content(user_request, category):
    message_list = [
        {"role": "system", "content": prompts.system_prompt},
        {"role": "user", "content": f"Category: {category}\nRequest: {user_request}"}   
    ]

    data = {
            "model": config.model,
            "messages": message_list,
            "stream": False,
            "format": "json"
        }
    
    response = requests.post(config.url, json=data, timeout=300)
    response.raise_for_status()
    results = response.json()
    ai_content = results ['message']['content']
    result = json.loads(ai_content)
    return result
    

def categorize_request(user_request):
    request = user_request.lower()

    categories = {
        "Sales": ["sales", "sell", "revenue"],
        "Marketing": ["marketing", "promote", "advertise", "instagram"],
        "Finance": ["expenses", "budget", "profit", "money"],
        "Customer Service": [
            "refund",
            "complaint",
            "complaining",
            "support",
            "late order",
            "order arrived",
            "customer issue"
        ]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in request:
                return category
    return "General"


def process_request(user_request):
    if not user_request.strip():
        raise ValueError("Request cannot be empty.")
    
    category = categorize_request(user_request)
    ai_result = generate_ai_content(user_request, category)
    summary = ai_result['summary']
    response = ai_result['response']
    result = {
        "category": category,
        "summary": summary,
        "response": response
    }

    return result


