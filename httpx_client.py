import httpx

# Проходим аутентификацию
login_payload = {
    "email": "user@example.com",
    "password": "string"
}
login_response = httpx.post("http://127.0.0.1:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()
print("Login data: ", login_response_data)

# Код создаёт экземпляр клиента httpx.Client, который позволяет управлять HTTP-соединениями и повторно использовать TCP-соединение между запросами.
# Далее инициализируем клиент с base_url, чтобы передать базовый URL и больше не прописывать вручную
# Дополняем timeout - теперь все запросы автоматически используют этот таймаут
# Добавляем заголовок Authorization, чтобы проходить аутентификацию
client = httpx.Client(
    base_url="http://127.0.0.1:8000",
    timeout=100,
    headers={"Authorization":f"Bearer {login_response_data['token']['accessToken']}"}
)
# Выполняем GET-запрос, используя клиент
get_user_me_response = client.get("/api/v1/users/me")
get_user_me_response_data = get_user_me_response.json()
print("Get user me:", get_user_me_response_data)
