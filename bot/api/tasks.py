from httpx import AsyncClient


class TasksAPI:
    client: AsyncClient

    def __init__(self, client: AsyncClient) -> None:
        self.client = client
