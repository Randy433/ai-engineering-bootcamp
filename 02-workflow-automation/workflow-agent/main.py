from workflow import process_request

def main():
    try:
        business_request = input("Enter a request? ")
        results = process_request(business_request)
        print("================================")
        print("AI WORKFLOW RESULT")
        print("================================")
        for category, item in results.items():
            print(f"{category}: {item}")
        print("================================")

    except ValueError:
        print("Request cannot be empty.")
if __name__ == "__main__":
    main()