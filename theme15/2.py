import requests

response = requests.get(
    "https://example.com/users/42"
)


if response.status_code == 200:
    print("Запрос успешен")
elif response.status_code == 404:
    print("Пользователь не найден")
elif response.status_code == 500:
    print("Сервер временно недоступен")
else:
    print("Запрос упал")
    print(response.text)




# response = requests.post(
#     "https://example.com/users",
#     json={
#         "name": "Alex",
#         "email": "alex@example.com",
#     },
# )
#
# print(response.status_code)

# response = requests.delete(
#     "https://example.com/users/42"
# )
#
# print(response.status_code)
