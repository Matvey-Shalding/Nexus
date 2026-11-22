from httpx import AsyncClient

from schemas.auth import GetAccountResponse


class AuthAPI:
    client: AsyncClient

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def confirm_link(self, telegram_user_id: int, link: str) -> str:
        data: dict[str, str | int] = {
            "telegram_user_id": telegram_user_id,
            "link": link,
        }

        res = (await self.client.post(url="/link", json=data)).json()

        return res.get("email")

    async def check_connection(
        self, telegram_user_id: int
    ) -> bool:
        res: GetAccountResponse = (
            await self.client.get(url="/account", headers={"user_id": str(telegram_user_id)})
        ).json()

        return res.get("is_connected")

    async def connect(
        self,
        telegram_user_id: int,
        link: str,
        telegram_username: str,
    ):

        data: dict[str, str | int] = {
            "telegram_user_id": telegram_user_id,
            "link": link,
            "telegram_username": telegram_username,
        }

        await self.client.post(url="/account", json=data)

    async def disconnect(self, telegram_user_id: int):
        await self.client.delete(
            url="/account", headers={"user-id": str(telegram_user_id)}
        )
