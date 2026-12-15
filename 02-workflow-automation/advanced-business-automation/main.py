from router import classify_request

def main():
    while True:
        try:
            request = input("Enter your request? or quit to exit: ").strip()
            request = request.lower()
            if not request:
                print("Request cannot be empty.")
                continue
            if request == "quit":
                break
            results = classify_request(request)
            if results['success'] == True:
                print(f"Success: {results['success']}")
                print(f"Category: {results['categories']}")
                print(f"Message: {results['message']}")
            else:
                print(f"Failure Message: {results['message']}")
        except ValueError:      
            print("Request cannot be empty.")

if __name__ == "__main__":
    main()