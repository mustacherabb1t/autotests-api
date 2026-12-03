from clients.api_client import APIClient

from typing import TypedDict
from httpx import Response

class CreateUserDict(TypedDict):
    """
    Описание структуры для создания пользователя.
    """
    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str

class PublicUsersClient(APIClient):
        """
        API-клиент для работы с публичными пользователями.
        """
    def create_user_api(self, request: CreateUserDict) -> Response:
        """
        Метод создает нового пользователя.

        :param request: Словарь с email, password, lastName, firstName, middleName
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/users", json=request)