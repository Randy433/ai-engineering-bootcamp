import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)

print(f"Status Code is: {response.status_code}")

data = response.json()
print(f"The title is: {data['title']}")
print(f"The body is: {data['body']}")