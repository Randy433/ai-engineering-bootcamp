from router import classify_request

def main():
    while True:
        try:
            request = input("Enter your request? or quit to exit ")
            if request == "quit":
                break
            results = classify_request(request)
            print(results)
        except ValueError:      
            print("Request cannot be empty.")

if __name__ == "__main__":
    main()