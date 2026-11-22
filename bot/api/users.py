from httpx import AsyncClient

from schemas.user import Profile


class UsersAPI:
    client: AsyncClient

    def __init__(self, client: AsyncClient):
        self.client = client

    async def get_profile(self, telegram_user_id: int) -> Profile:
        return (
            await self.client.get(
                url="/profile", headers={"user-id": str(telegram_user_id)}
            )
        ).json()
