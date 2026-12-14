def classify_request(user_request):
    user_request = user_request.lower()
    categories = {
            "Sales": ["sales", "sell", "revenue"],
            "Marketing": ["marketing", "promote", "advertise", "instagram"],
            "Refund": ["return", "reimbursement", "money back"],
            "Finance": ["expenses", "budget", "profit", "money"],
            "Customer Service": [
                "complaint",
                "complaining",
                "support",
                "late order",
                "order arrived",
                "customer issue"
            ],
            "General": ["advice", "encouragement"]
        }
    
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in user_request:
                return category
            
    return "Category not identified"