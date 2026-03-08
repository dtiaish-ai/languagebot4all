import httpx
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://backend:8000/api/v1")


class APIClient:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url

    async def telegram_register(
        self,
        telegram_id: int,
        telegram_username: str,
        email: str,
        full_name: str,
    ) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/auth/telegram-register",
                json={
                    "telegram_id": telegram_id,
                    "telegram_username": telegram_username,
                    "email": email,
                    "full_name": full_name,
                },
                timeout=10.0,
            )
            response.raise_for_status()
            return response.json()

    async def get_lessons(self, language: str = "de", token: str = None) -> list:
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/lessons",
                params={"language": language},
                headers=headers,
                timeout=10.0,
            )
            response.raise_for_status()
            return response.json()


api_client = APIClient()
