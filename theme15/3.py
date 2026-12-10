import requests


headers = {
    "Accept": "application/json",
    "Authorization": "Bearer token",
}

response = requests.get(
    "https://example.com/users",
    headers=headers,

)
print(response.headers)
print(
    response.headers["Content-Type"]
)

user_id = 42

response = requests.get(
    f"https://example.com/users/{user_id}"
)
