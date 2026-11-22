from httpx import AsyncClient

from .auth import AuthAPI
from .tasks import TasksAPI
from .users import UsersAPI


class APIClient:
    client: AsyncClient

    auth: AuthAPI

    users: UsersAPI

    tasks: TasksAPI

    def __init__(self, client: AsyncClient) -> None:
        self.client = client
        self.auth = AuthAPI(client)
        self.users = UsersAPI(client)
        self.tasks = TasksAPI(client)
