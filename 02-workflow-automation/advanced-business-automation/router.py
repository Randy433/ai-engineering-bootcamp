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
    match_categories = []

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in user_request:
                if category not in match_categories:
                    match_categories.append(category)
                break

    if match_categories:
        return {"success": True, "categories": match_categories, "message": "Categories identified successfully"}
    else:
        return {
    "success": False,
    "categories": [],
    "message": "Category not identified"
}
            